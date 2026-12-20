import asyncio
from dataclasses import asdict
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from agent_framework import BaseChatClient, ChatResponse, ChatResponseUpdate, Message, ResponseStream

from research import DEFAULT_CATALOG, build_workflow, load_catalog


class FakeClient(BaseChatClient):
    def __init__(self, *, empty=False, fail=False, empty_brief=False):
        super().__init__()
        self.calls = []
        self.active = 0
        self.max_active = 0
        self.empty = empty
        self.fail = fail
        self.empty_brief = empty_brief

    def _inner_get_response(self, *, messages, stream, options, **kwargs):
        async def respond():
            self.calls.append(list(messages))
            payload = json.loads(messages[-1].text)
            if "reports" in payload:
                self.coordinator_payload = payload
                text = "" if self.empty_brief else "# Synthesized brief\nUnconfirmed conjecture [catalog]."
            else:
                index = len(self.calls)
                self.active += 1
                self.max_active = max(self.max_active, self.active)
                try:
                    await asyncio.sleep(0.02)
                    if self.fail:
                        raise RuntimeError("model unavailable")
                    text = "" if self.empty else f"Assessment {index} [catalog]."
                finally:
                    self.active -= 1
            return ChatResponse(messages=[Message("assistant", [text])])

        if not stream:
            return respond()

        async def updates():
            response = await respond()
            yield ChatResponseUpdate(role="assistant", contents=response.messages[0].contents)

        return ResponseStream(
            updates(),
            finalizer=lambda updates: ChatResponse(
                messages=[Message("assistant", [content for update in updates for content in update.contents])]
            ),
        )


class WorkflowTests(unittest.IsolatedAsyncioTestCase):
    async def test_selected_team_runs_concurrently_then_synthesizes(self):
        conjecture = load_catalog(DEFAULT_CATALOG)[0]
        for count in (1, 3, 8):
            with self.subTest(agents=count):
                client = FakeClient()
                result = await build_workflow(
                    client, conjecture, count, "What would challenge the claim?"
                ).run(json.dumps({"conjecture": asdict(conjecture)}))
                self.assertEqual(len(client.calls), count + 1)
                self.assertEqual(client.max_active, count)
                self.assertEqual(client.active, 0)
                reports = client.coordinator_payload["reports"]
                self.assertEqual(len(reports), count)
                self.assertEqual(len({report["agent"] for report in reports}), count)
                self.assertEqual(client.coordinator_payload["conjecture"], json.loads(json.dumps(asdict(conjecture))))
                brief = result.get_outputs()[0]
                self.assertIn("# Synthesized brief", brief)
                for report in reports:
                    self.assertIn(report["report"], brief)

    async def test_empty_and_failed_research_reports_do_not_produce_success(self):
        conjecture = load_catalog(DEFAULT_CATALOG)[0]
        for client, error in (
            (FakeClient(empty=True), "Empty report"),
            (FakeClient(fail=True), "model unavailable"),
        ):
            with self.subTest(client=client):
                with self.assertRaisesRegex(RuntimeError, error):
                    await build_workflow(client, conjecture, 2, "Assess evidence").run("{}")
                self.assertFalse(hasattr(client, "coordinator_payload"))

    async def test_empty_coordinator_brief_is_an_error(self):
        conjecture = load_catalog(DEFAULT_CATALOG)[0]
        with self.assertRaisesRegex(RuntimeError, "coordinator returned an empty brief"):
            await build_workflow(
                FakeClient(empty_brief=True), conjecture, 3, "Assess evidence"
            ).run("{}")

    async def test_invalid_team_and_question_rejected(self):
        conjecture = load_catalog(DEFAULT_CATALOG)[0]
        for count, question in ((0, "Assess"), (9, "Assess"), (3, " ")):
            with self.subTest(count=count, question=question):
                with self.assertRaises(ValueError):
                    build_workflow(FakeClient(), conjecture, count, question)


class CatalogTests(unittest.TestCase):
    def test_invalid_catalog_rejected(self):
        valid = json.loads(DEFAULT_CATALOG.read_text())
        duplicate_source = json.loads(json.dumps(valid))
        duplicate_source[0]["sources"] *= 2
        bad_url = json.loads(json.dumps(valid))
        bad_url[0]["sources"][0]["url"] = "file:///etc/passwd"
        missing_evidence = json.loads(json.dumps(valid))
        missing_evidence[0]["sources"] = []
        for data in ({}, [], valid * 2, duplicate_source, bad_url, missing_evidence):
            with self.subTest(data=data), tempfile.TemporaryDirectory() as directory:
                path = Path(directory) / "catalog.json"
                path.write_text(json.dumps(data))
                with self.assertRaises(ValueError):
                    load_catalog(path)

    def test_cli_lists_and_rejects_unknown_selection_without_azure(self):
        listing = subprocess.run(
            [sys.executable, "research.py", "--list"], capture_output=True, text=True, check=True
        )
        self.assertIn("algal-modified-base:", listing.stdout)
        unknown = subprocess.run(
            [sys.executable, "research.py", "--conjecture", "missing"],
            capture_output=True, text=True,
        )
        self.assertNotEqual(unknown.returncode, 0)
        self.assertIn("unknown conjecture ID", unknown.stderr)


if __name__ == "__main__":
    unittest.main()

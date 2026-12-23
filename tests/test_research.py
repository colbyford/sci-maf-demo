import asyncio
from dataclasses import asdict
from email.message import Message as EmailMessage
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import AsyncMock, patch

from agent_framework import (
    BaseChatClient, ChatResponse, ChatResponseUpdate, Content, FunctionInvocationLayer,
    Message, ResponseStream,
)

from research import (
    DEFAULT_CATALOG, build_alternative_workflow, build_workflow,
    fetch_conjecture_page, load_catalog, main, research,
)


class FakeClient(BaseChatClient):
    def __init__(self, *, empty=False, fail=False, empty_brief=False, slow_brief=False):
        super().__init__()
        self.calls = []
        self.active = 0
        self.max_active = 0
        self.empty = empty
        self.fail = fail
        self.empty_brief = empty_brief
        self.slow_brief = slow_brief

    def _inner_get_response(self, *, messages, stream, options, **kwargs):
        async def respond():
            self.calls.append(list(messages))
            payload = json.loads(messages[-1].text)
            if "reports" in payload:
                self.coordinator_payload = payload
                if self.slow_brief:
                    await asyncio.sleep(0.02)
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


class ConversationClient(FunctionInvocationLayer, BaseChatClient):
    def __init__(self, *, handoff=False, unfinished=False, handoff_target="researcher_2"):
        super().__init__()
        self.calls = []
        self.progress = 0
        self.handoff = handoff
        self.handoff_target = handoff_target
        self.unfinished = unfinished

    def _inner_get_response(self, *, messages, stream, options, **kwargs):
        async def respond():
            self.calls.append(list(messages))
            text = messages[-1].text
            instructions = options.get("instructions", "")
            if '"reports":' in text:
                self.coordinator_payload = json.loads(text)
                contents = ["# Synthesized brief"]
            elif "is_request_satisfied" in text:
                self.progress += 1
                def item(answer):
                    return {"reason": "test", "answer": answer}
                contents = [json.dumps({
                    "is_request_satisfied": item(self.progress > 2 and not self.unfinished),
                    "is_in_loop": item(False),
                    "is_progress_being_made": item(True),
                    "next_speaker": item("researcher_1" if self.progress == 1 else "researcher_2"),
                    "instruction_or_question": item("Assess the evidence"),
                })]
            elif "Plan and delegate" in instructions:
                contents = ["Manager plan or final assessment"]
            elif self.handoff and len(self.calls) == 1:
                contents = [
                    "First assessment",
                    Content.from_function_call("handoff-1", f"handoff_to_{self.handoff_target}", arguments={}),
                ]
            else:
                contents = [f"Assessment {len(self.calls)}"]
            return ChatResponse(messages=[Message("assistant", contents)])

        return respond()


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

    async def test_page_and_previous_context_reach_researchers_and_coordinator(self):
        conjecture = load_catalog(DEFAULT_CATALOG)[0]
        client = FakeClient()
        credential = AsyncMock()
        foundry = AsyncMock()
        foundry.__aenter__.return_value = client
        with patch.dict("os.environ", {"FOUNDRY_PROJECT_ENDPOINT": "https://example.test", "FOUNDRY_MODEL": "test"}), \
             patch("research.AzureCliCredential", return_value=credential), \
             patch("research.FoundryChatClient", return_value=foundry):
            brief = await research(conjecture, 2, "Follow up?", "Page evidence", "Earlier brief")

        page = {"id": "conjecture-page", "url": conjecture.url, "text": "Page evidence"}
        for messages in client.calls:
            payload = json.loads(messages[-1].text)
            self.assertEqual(payload["conjecture_page"], page)
            self.assertEqual(payload["previous_context"], "Earlier brief")
            self.assertEqual(payload["question"], "Follow up?")
        self.assertIn("Research question: Follow up?", brief)
        self.assertIn(f"Conjecture page: {conjecture.url}", brief)

    async def test_progress_reports_agent_calls_and_waits_without_changing_brief(self):
        foundry = AsyncMock()
        foundry.__aenter__.return_value = FakeClient(slow_brief=True)
        with patch.dict("os.environ", {"FOUNDRY_PROJECT_ENDPOINT": "https://example.test", "FOUNDRY_MODEL": "test"}), \
             patch("research.AzureCliCredential", return_value=AsyncMock()), \
             patch("research.FoundryChatClient", return_value=foundry), \
             patch("research.HEARTBEAT_SECONDS", 0.005), \
             patch("sys.stderr", new_callable=io.StringIO) as stderr:
            brief = await research(load_catalog(DEFAULT_CATALOG)[0], 2, "Follow up?")
            status = stderr.getvalue()
            await asyncio.sleep(0.02)
            self.assertEqual(stderr.getvalue(), status)

        self.assertIn("researcher_1: call started.", status)
        self.assertIn("researcher_2: call completed.", status)
        self.assertIn("Waiting for agent or workflow activity", status)
        self.assertIn("coordinator: call started.", status)
        self.assertIn("coordinator: call completed.", status)
        coordinator_wait = status.split("coordinator: call started.", 1)[1].split(
            "coordinator: call completed.", 1
        )[0]
        self.assertIn("Waiting for agent or workflow activity", coordinator_wait)
        self.assertIn("Research brief complete.", status)
        self.assertNotIn("Waiting for agent", brief)
        self.assertNotIn("Follow up?", status)

    async def test_progress_stops_after_failure_and_cancellation(self):
        for cancel in (False, True):
            with self.subTest(cancel=cancel):
                client = FakeClient(fail=not cancel)
                foundry = AsyncMock()
                foundry.__aenter__.return_value = client
                with patch.dict("os.environ", {"FOUNDRY_PROJECT_ENDPOINT": "https://example.test", "FOUNDRY_MODEL": "test"}), \
                     patch("research.AzureCliCredential", return_value=AsyncMock()), \
                     patch("research.FoundryChatClient", return_value=foundry), \
                     patch("research.HEARTBEAT_SECONDS", 0.005), \
                     patch("sys.stderr", new_callable=io.StringIO) as stderr:
                    task = asyncio.create_task(research(load_catalog(DEFAULT_CATALOG)[0], 2, "Assess"))
                    if cancel:
                        async def wait_for_agent():
                            while not client.active:
                                if task.done():
                                    await task
                                await asyncio.sleep(0.001)
                        await asyncio.wait_for(wait_for_agent(), 2)
                        task.cancel()
                    with self.assertRaises(asyncio.CancelledError if cancel else RuntimeError):
                        await task
                    status = stderr.getvalue()
                    await asyncio.sleep(0.02)
                    self.assertEqual(stderr.getvalue(), status)
                    self.assertIn("did not complete", status)
                    self.assertNotIn("Research brief complete.", status)

    async def test_alternative_modes_use_context_and_synthesize_contributions(self):
        conjecture = load_catalog(DEFAULT_CATALOG)[0]
        for mode in ("sequential", "group_chat", "handoff", "magentic"):
            with self.subTest(orchestration=mode):
                client = ConversationClient(handoff=mode == "handoff")
                foundry = AsyncMock()
                foundry.__aenter__.return_value = client
                with patch.dict("os.environ", {"FOUNDRY_PROJECT_ENDPOINT": "https://example.test", "FOUNDRY_MODEL": "test"}), \
                     patch("research.AzureCliCredential", return_value=AsyncMock()), \
                     patch("research.FoundryChatClient", return_value=foundry), \
                     patch("sys.stderr", new_callable=io.StringIO) as stderr:
                    brief = await asyncio.wait_for(
                        research(conjecture, 2, "Follow up?", "Page evidence", "Earlier brief", mode), 20
                    )
                    status = stderr.getvalue()
                self.assertIn("researcher_1: call started.", status)
                self.assertIn("coordinator: call completed.", status)
                self.assertNotIn("Earlier brief", status)
                payload = client.coordinator_payload
                self.assertEqual(payload["previous_context"], "Earlier brief")
                self.assertEqual(payload["conjecture_page"]["text"], "Page evidence")
                self.assertEqual(payload["question"], "Follow up?")
                self.assertTrue(any(
                    '"previous_context": "Earlier brief"' in message.text
                    for call in client.calls[:-1] for message in call
                ))
                agents = [report["agent"] for report in payload["reports"]]
                self.assertIn("researcher_1", agents)
                self.assertIn("researcher_2", agents)
                self.assertIn("# Synthesized brief", brief)
                if mode == "sequential":
                    self.assertEqual(agents, ["researcher_1", "researcher_2"])
                    self.assertEqual(client.calls[1][-1].text, "Assessment 1")
                elif mode == "group_chat":
                    self.assertEqual(agents, ["researcher_1", "researcher_2", "researcher_1", "researcher_2"])
                    self.assertTrue(any(message.author_name == "researcher_2" for message in client.calls[2]))
                elif mode == "magentic":
                    self.assertEqual(client.progress, 3)
                    self.assertIn("research_manager", agents)

    async def test_handoff_without_a_transfer_is_an_error(self):
        client = ConversationClient()
        foundry = AsyncMock()
        foundry.__aenter__.return_value = client
        with patch.dict("os.environ", {"FOUNDRY_PROJECT_ENDPOINT": "https://example.test", "FOUNDRY_MODEL": "test"}), \
             patch("research.AzureCliCredential", return_value=AsyncMock()), \
             patch("research.FoundryChatClient", return_value=foundry), \
             self.assertRaisesRegex(RuntimeError, "did not transfer"):
            await research(load_catalog(DEFAULT_CATALOG)[0], 2, "Assess", orchestration="handoff")

    async def test_handoff_can_finish_after_skipping_to_last_researcher(self):
        client = ConversationClient(handoff=True, handoff_target="researcher_3")
        foundry = AsyncMock()
        foundry.__aenter__.return_value = client
        with patch.dict("os.environ", {"FOUNDRY_PROJECT_ENDPOINT": "https://example.test", "FOUNDRY_MODEL": "test"}), \
             patch("research.AzureCliCredential", return_value=AsyncMock()), \
             patch("research.FoundryChatClient", return_value=foundry):
            await research(load_catalog(DEFAULT_CATALOG)[0], 3, "Assess", orchestration="handoff")
        self.assertEqual(
            [report["agent"] for report in client.coordinator_payload["reports"]],
            ["researcher_1", "researcher_3"],
        )

    async def test_magentic_round_limit_does_not_produce_a_brief(self):
        foundry = AsyncMock()
        foundry.__aenter__.return_value = ConversationClient(unfinished=True)
        with patch.dict("os.environ", {"FOUNDRY_PROJECT_ENDPOINT": "https://example.test", "FOUNDRY_MODEL": "test"}), \
             patch("research.AzureCliCredential", return_value=AsyncMock()), \
             patch("research.FoundryChatClient", return_value=foundry), \
             self.assertRaisesRegex(RuntimeError, "did not finish"):
            await research(load_catalog(DEFAULT_CATALOG)[0], 2, "Assess", orchestration="magentic")

    def test_invalid_orchestration_and_team_rejected(self):
        for mode, count in (("bad", 2), ("group_chat", 1), ("handoff", 1), ("sequential", 0)):
            with self.subTest(mode=mode, count=count), self.assertRaises(ValueError):
                build_alternative_workflow(ConversationClient(), count, mode)


class CatalogTests(unittest.TestCase):
    def test_invalid_catalog_rejected(self):
        valid = json.loads(DEFAULT_CATALOG.read_text())
        duplicate_source = json.loads(json.dumps(valid))
        duplicate_source[0]["sources"] *= 2
        bad_url = json.loads(json.dumps(valid))
        bad_url[0]["sources"][0]["url"] = "file:///etc/passwd"
        missing_evidence = json.loads(json.dumps(valid))
        missing_evidence[0]["sources"] = []
        bad_page_url = json.loads(json.dumps(valid))
        bad_page_url[0]["url"] = "file:///etc/passwd"
        reserved_source = json.loads(json.dumps(valid))
        reserved_source[0]["sources"][0]["id"] = "conjecture-page"
        for data in ({}, [], valid * 2, duplicate_source, bad_url, missing_evidence, bad_page_url, reserved_source):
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

    def test_fetch_page_extracts_text_and_surfaces_failures(self):
        def response(body, content_type="text/html; charset=utf-8"):
            result = io.BytesIO(body)
            result.headers = EmailMessage()
            result.headers["Content-Type"] = content_type
            return result

        html = b"<html><head><script>ignore()</script></head><body><h1>Title</h1><p>Evidence</p></body></html>"
        with patch("research.urlopen", return_value=response(html)) as opener:
            text = fetch_conjecture_page("https://example.test/item")
            self.assertIn("Title\nEvidence", text)
            self.assertNotIn("ignore()", text)
            self.assertEqual(opener.call_args.args[0].full_url, "https://example.test/item")
        for body, content_type in ((b"", "text/html"), (b"x" * 2_000_001, "text/plain"), (b"x", "application/pdf")):
            with self.subTest(content_type=content_type, size=len(body)), \
                 patch("research.urlopen", return_value=response(body, content_type)), \
                 self.assertRaises(ValueError):
                fetch_conjecture_page("https://example.test/item")
        with patch("research.urlopen", side_effect=OSError("network unavailable")), self.assertRaises(OSError):
            fetch_conjecture_page("https://example.test/item")

    def test_cli_saves_and_reuses_context_without_overwriting_input(self):
        with tempfile.TemporaryDirectory() as directory:
            first = Path(directory) / "first.md"
            second = Path(directory) / "second.md"
            with patch("research.fetch_conjecture_page", return_value="source page") as fetch, \
                 patch("research.research", new_callable=AsyncMock, side_effect=["First brief", "Second brief"]) as run, \
                 patch("sys.stdout", new_callable=io.StringIO) as stdout, \
                 patch("sys.stderr", new_callable=io.StringIO) as stderr, \
                 patch("sys.argv", ["research.py", "--conjecture", "algal-modified-base", "--output", str(first)]):
                main()
                self.assertEqual(first.read_text(encoding="utf-8"), "First brief\n")
                self.assertEqual(run.call_args.args[-1], "concurrent")
                with patch("sys.argv", ["research.py", "--conjecture", "algal-modified-base",
                                        "--context", str(first), "--question", "Follow up?", "--output", str(second),
                                        "--orchestration", "group_chat"]):
                    main()
                self.assertEqual(second.read_text(encoding="utf-8"), "Second brief\n")
                self.assertEqual(run.call_args.args[3:], ("source page", "First brief\n", "group_chat"))
                self.assertEqual(run.call_args.args[2], "Follow up?")
                self.assertEqual(fetch.call_args.args[0], load_catalog(DEFAULT_CATALOG)[0].url)
                self.assertEqual(stdout.getvalue(), "First brief\nSecond brief\n")
                self.assertIn("Fetching the conjecture page", stderr.getvalue())
                self.assertIn("Saved research brief", stderr.getvalue())
            with patch("sys.argv", ["research.py", "--conjecture", "algal-modified-base",
                                    "--context", str(first), "--output", str(first)]), \
                 patch("sys.stderr", new_callable=io.StringIO), self.assertRaises(SystemExit):
                main()
            self.assertEqual(first.read_text(encoding="utf-8"), "First brief\n")

    def test_cli_does_not_save_when_fetch_or_research_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "brief.md"
            argv = ["research.py", "--conjecture", "algal-modified-base", "--output", str(output)]
            for fetch_error, research_error in ((OSError("fetch failed"), None), (None, RuntimeError("model failed"))):
                with self.subTest(fetch_error=fetch_error, research_error=research_error), \
                     patch("sys.argv", argv), patch("sys.stderr", new_callable=io.StringIO), \
                     patch("research.fetch_conjecture_page", side_effect=fetch_error, return_value="page"), \
                     patch("research.research", new_callable=AsyncMock, side_effect=research_error), \
                     self.assertRaises(SystemExit):
                    main()
                self.assertFalse(output.exists())


if __name__ == "__main__":
    unittest.main()

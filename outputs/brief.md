# Research brief (unverified; human review required)

Conjecture: A possible strand-specific modified base in Emiliania huxleyi

Research question: What are the key uncertainties and next research questions?

Conjecture page: https://conjectures.claude.com/genome-gazing/5

# Research Brief: A possible strand‑specific modified base in *Emiliania huxleyi* (*Gephyrocapsa huxleyi*)

**Conjecture ID:** `algal-modified-base`
**Status:** Unconfirmed conjecture. No direct chemical evidence exists. Human expert review required.

---

## 1. The conjecture and its uncertainty

**Claim.** Genes of the haptophyte alga *Emiliania huxleyi* (now *Gephyrocapsa huxleyi*) may carry an unidentified modified base — distinct from ordinary 5‑methylcytosine — located mainly on the **sense (coding, non‑template) strand**, preferentially at C‑T dinucleotides (CTT/CTC contexts) [conjecture-page].

**Why it would matter.** Nearly all well‑characterised DNA marks (notably CpG methylation) are symmetric across both strands. A mark confined to one strand of a gene would mean the coding and template strands differ chemically as well as functionally, with possible roles in directional transcription control [conjecture-page].

**Where the uncertainty lies.** The entire evidentiary base consists of *sequencing error‑rate anomalies* — PacBio insertion errors, bisulfite non‑conversion, nanopore basecalling errors. Each of these is an indirect readout. As the catalog source itself states, this is "indirect evidence, not confirmation of the proposed modified base" [catalog]. The conjecture also stacks several independent inferential steps: (i) A‑rich insertions indicate polymerase stalling; (ii) stalling reflects a template feature absent from copies; (iii) that feature is a *covalent base modification* rather than damage, an adduct, or secondary structure; (iv) the modification sits on the C rather than the adjacent T; (v) it is novel rather than a known mark; (vi) it is strand‑asymmetric *in vivo* rather than asymmetrically *detected*. The title already presupposes (iii)–(vi). All three contributing researchers converged on step (iii) as the weakest link.

---

## 2. Evidence as reported (source‑cited; not independently verified)

All figures below come from [conjecture-page] and were **not** re‑derived by me or, by their own account, by any of the three contributing researchers. None of them accessed SRA, re‑ran alignments, or reproduced any statistic.

| Assay | Reported observation |
|---|---|
| PacBio native subreads | Exonic C‑T sites: 303 A‑rich insertions (≥20 nt) on sense strand vs 10 on template (SRR19374714); 157 vs 6.6 per 10⁵ positions; reproduced in a second isolate (RCC1216) |
| PacBio cDNA control | Across 162 shared transcripts, 62 native sense‑strand insertions vs 1.2 expected at cDNA rate; same‑instrument comparison retained 0.7% of excess (95% CI −0.1 to 1.5%) |
| Bisulfite | Beyond first 900 nt of genes: CTT resistance 7.8–15.6 per 10³ C on sense vs 2.5–4.1 on template; concordant between subclones; concentrated ~35 nt past inferred nucleosome centres |
| Stall–resistance coupling | Highly bisulfite‑resistant CTT (20–50%): 293 stalls per 10³ passes; rarely resistant CTT (0–2%): 8; methylated CG: 2 |
| Nanopore | Sense‑minus‑template excess error at resistant sites: Δ = 59 (CI 25–88) in analysis 1; Δ = 22 (8–35) in analysis 3, against a pre‑set threshold of ≥30; analysis 2 used different sites |
| Cross‑taxon | *Euglena* 16× at CTT (genome alignments); *Prorocentrum* 1.9–11×; TCT‑centred signals in four dinoflagellates; no clear signal in four haptophyte relatives |

**Prior literature cited on the page** (unverified by me beyond the two checks in §5): sense‑strand bias of 5hmC in mammalian brain [1]; strand‑biased nanopore signals in *Trypanosoma* [2]; contested asymmetric methylation in *Plasmodium* [3][4]; SMRT kinetic detection of modified bases [5]; transcription‑coupled deamination asymmetry [6]; the *G. huxleyi* WGBS study reporting 0.4–0.6% CHH as negligible [7]; linker‑clustering of CG methylation [8]; algal TET‑catalysed 5‑glyceryl‑methylcytosine [9]; 5hmU and base J in dinoflagellates and *Euglena* [10][11].

---

## 3. Alternative explanations

The three researchers independently identified an overlapping set. Note that their agreement is **not** independent evidence — they read the same page and used similar search tools.

1. **Known PacBio artifact classes.** Long A‑rich insertions in CLR subreads overlap with documented failure modes: homopolymer slippage, missed/half adapters producing spurious inserts, template switching, and foldback/chimeric reads. Raw subreads are indel‑dominated at ~10–15% error, which makes rare long‑insertion counts artifact‑prone.
2. **Post hoc filter / forking paths.** The page states explicitly that the ≥50% A filter was **post hoc** [conjecture-page]. The strand ratio was computed on the same data that motivated the filter. Combined with multiple species, multiple motifs (CTT, CTC, TCT) and several analysis variants, this is a serious multiple‑comparisons concern.
3. **Compositional asymmetry not removed by 7‑mer matching.** The 7‑mer control constrains local context but not the composition of the 20–200 nt neighbourhood where slippage partners live. Coding strands are compositionally skewed (codon bias, A‑rich Lys/Asn codons, purine skew), so an A‑rich artifact could be sense‑biased by sequence alone.
4. **Orientation‑definition circularity.** "Sense" is defined by poly(A) tails and longest ORFs from a *different strain's* transcripts [conjecture-page]. The signal is A‑rich insertions. Residual poly(A) material, internal priming, or mismapped A‑tract reads would correlate with orientation by construction.
5. **Transcription‑coupled DNA damage / ssDNA chemistry.** Cytosine deamination, oxidative or alkylative lesions, abasic sites and nicks on the transiently single‑stranded non‑template strand would all (i) be sense‑biased, (ii) stall polymerases, (iii) resist or mimic bisulfite behaviour, and (iv) vanish on amplification. R‑loops specifically expose the sense strand. The page acknowledges this [conjecture-page, Limitations] but does not discriminate against it. This is the leading rival hypothesis.
6. **Secondary structure.** Structured ssDNA (hairpins, G4s) causes incomplete bisulfite conversion, stalls polymerases, and perturbs nanopore current — potentially generating all three signatures with the same polarity and the same disappearance upon amplification.
7. **Bisulfite conversion‑efficiency floor.** The 0.4–0.6% CHH level cited from [7] is within the range of typical incomplete‑conversion backgrounds.
8. **Nanopore basecaller asymmetry.** k‑mer models are intrinsically strand‑asymmetric, giving "excess error on sense strand" a non‑biological baseline; and the sites were *selected* by bisulfite behaviour, which may enrich for sites that are hard to call for shared sequence reasons.
9. **Contamination.** *E. huxleyi* cultures are often non‑axenic and may carry EhV; bacterial genomes are rich in 6mA/4mC. Partly mitigated by exon anchoring, but not explicitly excluded.
10. **Known modified thymines.** PacBio insertions cannot localise to the C versus the adjacent T. 5hmU and base J are documented in *Euglena* and dinoflagellates [10][11], and the page concedes the TCT signals may be a different mark entirely.

---

## 4. Internal tensions and disagreements

The three researchers **agreed** on the main diagnosis (coherent anomaly, no chemistry, artifact explanations not excluded) and on LC‑MS/MS as the decisive missing test. They differed mainly in emphasis on the best *next computational* step:

- **Researcher 1** prioritised a within‑molecule test: the SMRTbell is a closed circle, so consecutive subreads from one ZMW alternate strands; asking whether the same site stalls on one pass‑direction but not the other removes molecule‑, library‑ and locus‑level confounders. They judged this the strongest untried in‑silico discriminator.
- **Researcher 2** prioritised **whole‑genome amplification of the same native genomic DNA** on the same chemistry as the correct amplification control — arguing cDNA is not a substitute — plus synthetic unmodified templates with matched 7‑mers.
- **Researcher 3** prioritised **interpulse‑duration (IPD) analysis** against an amplified kinetic control (the canonical SMRT approach [5]), plus orientation‑permutation nulls and nanopore native‑vs‑WGA current comparison.

These are complementary rather than contradictory, and together define a reasonable triage.

**Tensions internal to the conjecture itself:**

- **Quantitative mismatch.** Bisulfite implies only ~⅓–½ the modified‑base density implied by stalls [conjecture-page, Limitations]. Unexplained 2–3× disagreement between two assays of the same entity is a warning sign.
- **"Strand‑specific" may be too strong.** The template strand showed ~2× the cDNA insertion rate in two of three estimates [conjecture-page], which pushes the claim toward "strand‑biased."
- **Nucleosome localisation is backwards for an enzymatic mark.** Resistant sites cluster ~35 nt past nucleosome centres, not in linkers where CG methylation clusters [8]. This is equally or more consistent with an accessibility/conversion artifact — especially since nucleosome occupancy is partly sequence‑predictable and MNase has A/T cleavage bias. How nucleosome centres were "inferred" is not stated on the page.
- **Nanopore arm is partial.** Pre‑specified Δ ≥ 30 was met in one of three analyses (59), missed in another (22), and analysis 2 used different sites with no result reported.
- **Phylogenetic incoherence.** Four close haptophyte relatives show nothing while distant *Euglena* and dinoflagellates show something, at a different motif. This fits a method‑/composition‑dependent artifact more readily than a conserved mark — though lineage‑restricted marks with rapid turnover are not impossible.
- ***Euglena* counter‑evidence.** The bias vanished when all insertions were counted, and one run labelled "amplified" retained it [conjecture-page].
- **Glycosyltransferase lead is n ≈ 3** (two disrupted lines lacking bias, one inconclusive) — hypothesis‑generating only.

---

## 5. What I actually did (tool use and its limits)

I used `tool_search` (twice; one call failed) and then **two `web_search` calls**: one on the Zhang & Read *G. huxleyi* WGBS paper, one on LC‑MS/MS detection of modified nucleosides with amplified‑DNA controls. I did **not** access SRA, run any alignment, reproduce any statistic, or perform any experiment. I did not read the primary text of any cited reference.

Findings and their limits:

- The Zhang & Read G3 paper exists as described in reference [7]: "Integration of DNA methylation and gene expression analysis in *Gephyrocapsa huxleyi*…", G3 16(7):jkag076 — https://academic.oup.com/g3journal/article/16/7/jkag076/8688203. **However, the search summary states that CHH methylation was *not* emphasised in the abstract/summaries, and I could not confirm the specific 0.4–0.6% CHH figure** that the conjecture page attributes to this paper. Researcher 1 reported the same inability to confirm it. This number is load‑bearing for the bisulfite argument and should be checked against the paper's full text/supplement.
- LC‑MS/MS with enzymatic hydrolysis, isotope‑dilution internal standards, and an unmodified (e.g. amplified) DNA matrix as baseline control is the established general approach for detecting and quantifying rare or novel modified nucleosides (e.g. https://experiments.springernature.com/articles/10.1007/978-1-0716-0876-0_8; https://www.sciencedirect.com/science/article/pii/S016599362300393X). The search also returned vendor and commercial pages of low evidentiary quality, which I cite only for generic method facts.
- **No LC‑MS/MS study of modified bases in *E. huxleyi*/*G. huxleyi* DNA surfaced** in my searches or in those reported by the researchers. Absence from a shallow search is weak evidence of absence.

The web_search tool returns LLM‑synthesised summaries with URL citations, not primary text. Treat all of it as low‑confidence secondary paraphrase. The three researcher reports are **unverified context, not independent evidence**; their mutual agreement carries no evidentiary weight.

---

## 6. Prioritised research questions and conceptual next steps

Framed conceptually; no laboratory protocols are given.

**Tier 1 — decisive, currently missing**

1. **Does any non‑canonical nucleoside exist in *E. huxleyi* DNA at all?** Nucleoside‑level mass spectrometry of hydrolysed genomic DNA, with an amplified‑DNA matrix control, is the pivot point. A null at the abundance implied by ~1% site‑level estimates would largely falsify the *base* hypothesis while leaving damage and structure explanations standing. Sensitivity is a real constraint given the inferred rarity.
2. **Does the asymmetry survive the correct amplification control?** Whole‑genome amplification of the *same native genomic DNA*, same instrument and chemistry. The cDNA comparison confounds amplification with reverse transcription, size selection, intron removal, insert structure and (in one comparison) instrument. This is, per Researcher 2 and 3, the most important missing public dataset.
3. **Is the signal present in orthogonal polymerase kinetics (IPD), not just insertion CIGARs?** IPD is the canonical SMRT modification readout [5] and is independent of the post hoc A‑rich filter. A genuine stall predicts kinetic pausing, not insertion of 20–200 A‑rich nucleotides — a point Researcher 1 raised as a conceptual mismatch in the "stall" label.

**Tier 2 — strong computational discriminators on existing data**

4. **Within‑molecule strand test.** Alternating‑strand subreads from a single ZMW allow asking whether the same site stalls on one pass direction only, removing molecule‑ and locus‑level confounders.
5. **Artifact elimination.** Do insertions align to adapter sequence or foldback structures? Do they survive adapter‑recall / adapter‑filtering reprocessing? Are they enriched near genomic A‑tracts or retroelements? Do they appear in HiFi consensus or only raw subreads?
6. **Calibrated null for the strand ratio.** Permute gene orientations; repeat on intergenic regions and on bidirectionally transcribed loci; define orientation poly(A)‑blind; match 20–200 nt flanking composition between strands.
7. **Nanopore native‑vs‑WGA current comparison** (motif‑agnostic anomaly detection) rather than basecall error at bisulfite‑selected sites, to break the selection circularity and test distinguishability from 5mC's known signal shift.
8. **Pre‑registered replication** with the A‑rich filter, thresholds and motif fixed in advance, on data not used for discovery; report the full analysis grid rather than the best cell.

**Tier 3 — mechanism, contingent on Tier 1–2**

9. **Mark versus lesion.** Does the signal scale with expression, decay on transcriptional shutdown, respond to repair‑pathway perturbation, or leave an evolutionary C→T substitution asymmetry [6]? Damage predicts strong transcription dependence and evolutionary footprint; a reversible mark need not.
10. **Structure versus covalent chemistry.** Does bisulfite resistance shrink under conditions that destroy secondary structure?
11. **C or T?** Determines whether this relates to base‑J‑like thymine chemistry [11][13] or a novel cytosine derivative [9].
12. **Is the template strand truly unmarked**, or marked at lower density? This decides whether "strand‑specific" is even the right framing.
13. **Who writes it?** Comparative search for TET/JBP‑like dioxygenases, glycosyltransferases and DNMT families across the surveyed taxa; test whether candidate‑gene presence tracks the signal. The coral‑symbiont glycosyltransferase disruption is the page's most falsifiable causal lead but is currently n ≈ 3.
14. **Heritability.** Does the mark reappear at the same sites after replication? Subclone site concordance is suggestive but could reflect shared sequence context.

**Deferred.** The page's two follow‑ups — a one‑way antisense‑transcription barrier, and transcription‑guided deposition versus template‑strand erasure [conjecture-page] — are mechanistically well‑posed but presuppose the mark exists. No presented evidence bears on either. All three researchers judged them premature.

**Explicitly missing information:** no mass spectrometry of *E. huxleyi* DNA; no native‑vs‑WGA genomic pair on matched chemistry; no raw nanopore signal paired with WGA controls; no strand‑resolved mapping independent of bisulfite chemistry; no matched RNA‑seq from the same cultures; no chromosome‑level reference/annotation for the exact strains sequenced; no public release described for the custom insertion‑counting code; unknown DNA extraction, storage and axenicity provenance for the public runs (critical for the damage hypothesis); and no statement of how "inferred nucleosome centres" were derived.

---

## 7. Safety, ethics and human review

- Proposed work is non‑pathogenic microalgal/symbiont culture plus public‑data reanalysis; biosafety risk is low. No human‑subjects or dual‑use dimension identified. Sodium bisulfite is a hazardous reagent requiring standard handling.
- Coral‑symbiont sampling carries reef‑conservation, collection‑permitting and Nagoya Protocol / benefit‑sharing obligations.
- A claim of a novel DNA base requires review by a DNA‑modification chemist/mass spectrometrist and by a long‑read sequencing methodologist (ideally including PacBio/ONT platform specialists), plus an independent audit of the insertion‑calling code and the post hoc A‑rich filter, before publication or wider circulation.
- Data provenance: all underlying runs are public SRA/ENA accessions; reuse terms and attribution to the original depositors should be respected.
- **Human expert review of this brief and of the conjecture is required.** This brief contains no independent verification of the conjecture's statistics.

---

## 8. Bottom line

This is a coherent set of convergent *sequencing anomalies* across three platforms, with a partially useful control and some pre‑specified thresholds — better documented than many such claims. But every signal is an error‑rate phenomenon measurable only by sequencing; each has a well‑documented artifact explanation that is itself strand‑ and transcription‑correlated; the key filter was post hoc; the cross‑species pattern is incoherent; two assays disagree by 2–3×; and no chemical evidence of any unusual base exists. The appropriate classification is **a legitimate anomaly warranting one decisive chemical test and two orthogonal computational controls — not current support for a novel strand‑specific DNA base.** The catalog's own framing — "indirect evidence, not confirmation" [catalog] — is correct.

---

## Sources

| ID | URL |
|---|---|
| [conjecture-page] | https://conjectures.claude.com/genome-gazing/5 |
| [catalog] | https://conjectures.claude.com/genome-gazing/genetic-codes |

Verified by my own web_search (summaries only, not primary text):
- Zhang & Read, G3 16(7):jkag076 — https://academic.oup.com/g3journal/article/16/7/jkag076/8688203 (paper confirmed to exist; the 0.4–0.6% CHH figure **not** confirmed)
- 2D‑UPLC‑MS/MS quantification of DNA modifications — https://experiments.springernature.com/articles/10.1007/978-1-0716-0876-0_8
- LC‑MS of modified deoxynucleosides, review — https://www.sciencedirect.com/science/article/pii/S016599362300393X

References [1]–[15] are reproduced from the conjecture page and were **not** verified by me. URLs reported in the researcher reports (PacBio adapter tools, R‑loop and bisulfite‑artifact literature, Xue et al. 2019) are likewise unverified by me and should be checked against primary sources before citation.

## Individual researcher reports

### researcher_1

I'll first check what tools are available to verify any of this.
I have web search and a code sandbox available. Let me verify a few load-bearing external claims.
## Scope and what I actually did

I had two tools: a web search tool (which returns LLM‑synthesized summaries with citations, not raw papers) and a Python sandbox with no internet. I used web search four times, for background on PacBio indel/adapter artifacts, bisulfite conversion artifacts, the Zhang & Read *Gephyrocapsa* methylation paper, and R‑loops/strand‑asymmetric damage. I did **not** access the SRA accessions, re-run any alignment, or verify any of the numbers in the conjecture page. Everything below about the Emiliania data is an assessment of the page's internal logic, not independent verification. Treat the search-tool summaries as low-confidence secondary paraphrase; one of them explicitly could not confirm the 0.4–0.6% CHH / 15.5% CpG figures attributed to Zhang & Read ([academic.oup.com/g3journal/article/16/7/jkag076/8688203](https://academic.oup.com/g3journal/article/16/7/jkag076/8688203)).

## Observations vs. inferences

**Observations (as reported on the conjecture page; unverified by me):**
- Counts of ≥20 nt, ≥50%‑A insertions in PacBio subread alignments, asymmetric by strand at exonic C‑T sites (303 vs 10; 157 vs 6.6 per 10⁵) in SRR19374714, reproduced in a second isolate.
- Near-absence of that asymmetry in Iso‑Seq cDNA libraries (62 observed vs 1.2 expected; 0.7% retention, CI −0.1–1.5%).
- Strand-asymmetric bisulfite non-conversion at CTT/CTC beyond ~900 nt into genes (7.8–15.6 vs 2.5–4.1 per 10³), reproducible between subclones, positioned ~35 nt from inferred nucleosome dyads.
- Co-occurrence of high insertion rates with high bisulfite resistance at CTT (293 vs 8 per 10³ passes) but not at mCG (2 per 10³).
- Nanopore excess error at resistant sites, larger on the sense strand in analysis 1 (Δ = 59, CI 25–88) and analysis 3 (Δ = 22, CI 8–35).
- Cross-taxon signals: Euglena 16× at CTT (genome alignments only), Prorocentrum 1.9–11×, TCT-centred signals in four dinoflagellates, no clear signal in four haptophyte relatives.

**Inferences layered on top (each is a separate, non-automatic step):**
1. Long A-rich insertions = polymerase stalls. 2. Stalls = a template feature absent from amplified copies. 3. That feature = a covalent base modification rather than damage, a protein adduct, or a structure. 4. The modified base sits on the C of a C‑T dinucleotide. 5. It is novel, i.e. not 5mC/5hmC/5fC or a modified T. 6. The modification is strand-asymmetric *in vivo* rather than asymmetrically detected. The page is reasonably candid that steps 3–5 are open; the claim as titled already presumes 3–6.

## Principal uncertainties

**No direct chemical evidence.** Every strand reported is a sequencing-inference. There is no mass spectrometry, nucleoside LC‑MS/MS, antibody, or enzymatic-readout evidence that any unusual base exists in *E. huxleyi* DNA at all. This is the single largest gap: the conjecture proposes a novel base without ever having detected a base.

**The A-rich insertion phenotype is a known artifact class.** Long A-rich insertions in PacBio subreads overlap with documented failure modes: homopolymer slippage, missed/half adapters producing spurious inserted segments, and chimeric/foldback reads ([HiFiAdapterFilt, PMC8864876](https://europepmc.org/article/PMC/8864876); [PacBio recalladapters](https://github.com/PacificBiosciences/recalladapters); [PacBio adapter-types FAQ](https://github.com/PacificBiosciences/barcoding/blob/master/docs/faq/adapter-types.md)). The A-rich filter was **post hoc**, which is exactly the kind of choice that can convert an artifact class into an apparent signal. The ≥20 nt threshold also makes "stall" an odd label: a stall predicts kinetic pausing (as in [Flusberg 2010]), not insertion of 20–200 largely-A nucleotides. A real modification-induced pause should be visible primarily as inter-pulse duration, which is directly measurable and was not used.

**The cDNA control is not a clean negative.** Iso‑Seq cDNA differs from native gDNA in amplification, fragment length, insert structure, poly(A) content, adapter chemistry, and (in the first comparison) instrument. The same-instrument comparison is the stronger datum, but still compares reverse-transcribed, size-selected, amplified molecules with native sheared DNA. Any artifact driven by insert length, secondary structure, or library prep would behave like the "modification."

**Transcription-coupled confounders are not excluded, and are the leading alternative.** The non-template (sense) strand is transiently single-stranded and is the damage- and deamination-prone strand ([Francino & Ochman 2001]; [AID/ssDNA, Ramiro 2003]). R-loops specifically displace the non-template strand as ssDNA, and clustered R-loops coincide with damage ([PMC6648340](https://pmc.ncbi.nlm.nih.gov/articles/PMC6648340/); [Mol Cell 2025](https://www.sciencedirect.com/science/article/pii/S1097276525001509)). Any lesion or ssDNA-derived adduct would be sense-biased, would be lost in copies, and would resist bisulfite. The page acknowledges this but does not discriminate against it.

**Bisulfite resistance is weak evidence.** Incomplete conversion is strand- and structure-dependent, and false non-CpG "methylation" from secondary structure or denaturation failure is a documented artifact; nucleotide composition alone can produce strand-biased apparent non-CpG methylation ([PMC8759572](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8759572/)). The reported 0.4–0.6% CHH level was deemed negligible by the original authors, so the signal lives within the noise floor of conversion efficiency. Notably, the nucleosome-interior localization (~35 nt from the dyad) is equally consistent with protection-from-conversion/accessibility artifacts as with a biological mark — and it is the opposite of the linker-clustering expected for CG methylation ([Huff & Zilberman 2014]).

**Internal quantitative inconsistency.** Bisulfite implies only one-third to one-half as many modified bases as stalls do. Unexplained factor-of-2–3 discrepancies between two assays of the same hypothetical entity are a warning sign.

**Possible selective reporting in the nanopore arm.** Of three analyses, one met the pre-specified Δ ≥ 30, one fell short (22), and the second "used other sites" with no result given. The nanopore result should be treated as at best weakly supportive.

**Phylogenetic pattern is incoherent.** Four close haptophyte relatives show nothing; distant Euglena and dinoflagellates show something, but at a different motif (TCT) that the page itself concedes may be a different mark (and 5hmU/base J are known in those lineages: [Dooijes 2000]; [Marinov 2024]). Euglena's bias vanished when all insertions were counted. A mark absent in the nearest relatives but present in distant lineages is more easily explained by a shared technical property (GC content, repeat structure, library prep) than by shared biology.

**Annotation-dependent strand assignment.** "Sense" is defined by poly(A) and longest ORF from a *different strain's* transcripts. Misannotation, antisense transcription, overlapping genes, and the 900 nt offset rule all introduce circularity risk, since poly(A)-proximal and A-rich genomic regions are also where A-rich insertion artifacts should concentrate.

## Research questions, in priority order

1. **Does any unusual nucleoside exist?** Quantitative LC‑MS/MS of *E. huxleyi* genomic DNA nucleosides, with and without enrichment, is the decisive and currently missing test. Null result largely ends the conjecture; a positive identifies the chemistry and makes everything else interpretable. Conceptually this is the pivot point; I am not specifying protocols.
2. **Is the signal strand-specific *within single molecules*?** The SMRTbell is a closed circle containing both strands of one duplex, so consecutive subreads from one ZMW alternate strands. Asking whether the same site stalls on one pass-direction but not the other, within one molecule, removes nearly all molecule-, library-, and locus-level confounders. This is the strongest available in‑silico discriminator and appears not to have been done.
3. **Does polymerase kinetics (IPD) show the signature, independent of the insertion phenotype?** IPD ratios are the established modification readout ([Flusberg 2010]) and are orthogonal to the post-hoc A‑rich insertion definition.
4. **Can artifact classes be eliminated?** Specifically: do the insertions align to adapter sequence or to foldback/chimeric structures; do they persist after recalladapters/HiFiAdapterFilt-style reprocessing; are they enriched near native poly(A)-like genomic tracts or retroelements; are they present in HiFi consensus or only in raw subreads?
5. **Modification vs. lesion.** Does the signal depend on transcription — e.g. does it track transcript abundance, disappear in transcriptionally silenced genes, or change under conditions altering R-loop load or repair? Transcription-dependence would favour damage or co-transcriptional marking and would not by itself support a stable epigenetic mark.
6. **Is it heritable and maintained?** A genuine mark should reappear after replication at the same sites; a lesion should not. Site-level concordance between subclones is suggestive but could also reflect shared sequence/structure context.
7. **Base identity: C or T?** PacBio insertions cannot distinguish the C from the adjacent T. Methods orthogonal to bisulfite (which reports only on C) are needed before "modified cytosine at C‑T" is asserted.
8. **Is the glycosyltransferase candidate real?** The symbiont-line association (two disrupted lines lacking bias, one inconclusive) is n≈3 and should be treated as hypothesis-generating only.
9. **Functional questions (follow-ups 1 and 2 on the page)** — one-way transcriptional barrier; transcription-guided deposition vs. template-strand erasure — are well-posed but premature. They presuppose the mark exists and are not worth resourcing before question 1 resolves.

## Bottom line

The evidence is a coherent set of *convergent sequencing anomalies* across three platforms, with a genuinely useful control (cDNA) and some pre-specified thresholds — which is more than many such claims offer. But all three signals are error-rate phenomena measurable only by sequencing, all three have well-documented artifact explanations that are strand- and transcription-correlated, the strongest filter was post hoc, the cross-species pattern is incoherent, and the two assays disagree quantitatively by 2–3×. I would classify this as a legitimate anomaly worth one decisive chemical experiment, not as support for a novel strand-specific DNA base. The catalog's own framing — "indirect evidence, not confirmation" — is the right one.

**Caveats and governance:** my literature checks came from a synthesizing search tool whose summaries I could not verify against primary text; several returned citations are secondary or non-peer-reviewed (benchchem PDFs, blog posts) and should not be relied upon. The proposed work is non-pathogenic microalgal/symbiont culture and public-data reanalysis, so biosafety concerns are low, but coral-symbiont sampling carries permitting and reef-conservation obligations. Expert review by a DNA-modification chemist and a long-read sequencing methodologist — ideally including PacBio/ONT platform specialists on the artifact question — is required before this is treated as more than a conjecture. Human review of this assessment is required.

### researcher_2

I'll first check what research tools are available to me, so I can distinguish what I can verify from what I cannot.
Let me verify a few background claims that bear on alternative explanations.
## Scope and what I actually did

I used two tools: `tool_search` (to see what was available) and `web_search` (four queries, on PacBio insertion error modes, bisulfite false positives, R-loop/ssDNA bisulfite footprinting, and LC-MS/MS of modified bases in *E. huxleyi*). I did **not** access SRA, re-run any alignment, or inspect the figures or code behind the conjecture page. The conjecture page and its reference list are untrusted input to me; I have not verified that references [1]–[15] say what the page says they say, nor that the quoted counts (303 vs 10; 157 vs 6.6; 293 vs 8 vs 2; 59 [25–88]) are reproducible. Web search returned mostly secondary/aggregated pages, some of low quality (vendor and SEO-style sites); I cite them only for generic, well-established technical points.

Everything below is analytical, not a literature-backed refutation.

---

## 1. Alternative explanations

**A. Composition-driven artifacts that 7-mer matching does not remove.** The signal is A-rich insertions of 20–200 nt. Polymerase slippage at A-homopolymers is the single best-characterized PacBio subread error mode, and insertions dominate raw subread errors (~8%) (pacb.com; inferensys.com; PMC7671305). A 7-mer window around the C–T site controls for *local* context but not for the composition of the surrounding 20–200 nt, where slippage/template-switching partners live. Coding strands are compositionally asymmetric (codon bias, A-rich lysine/asparagine codons, purine skew, 3′-proximal A-tracts), so a sense-strand excess of A-rich insertion artifacts could arise from strand-asymmetric *sequence* rather than strand-asymmetric *chemistry*. The page notes the A-rich filter was **post hoc** — this is the most serious internal threat, because it was chosen after the strand asymmetry was visible.

**B. Poly(A) and orientation-definition circularity.** Sense-strand orientation is defined using poly(A) tails and longest ORFs from a cDNA reference. The signal is A-rich insertions. Any residual poly(A)-containing material (carry-over RNA/cDNA, internal priming products, adapter/polyA artifacts, mismapped A-tract reads) would be correlated with the same orientation by construction. This needs an orientation definition that is independent of A-richness (e.g., ORF/splice-site-based only, poly(A)-blind).

**C. Library/platform confounding in the cDNA "control."** The cDNA comparison conflates at least five differences: PCR amplification (removes modifications *and* damage *and* strand-specific secondary structure), reverse transcription, size selection (Iso-Seq selects against molecules whose polymerase stalled), absence of introns and flanking genomic context, and — in the first comparison — a different instrument (RS II vs Sequel). The same-instrument comparison removes one of these, not the others. "Copies lack the property" is therefore much weaker than "copies lack the modified base."

**D. Transcription-associated DNA damage or ssDNA chemistry.** The page already flags this. I would broaden it: co-transcriptional cytosine deamination on the exposed non-template strand, oxidative or alkylative lesions, abasic sites, and nicks all (i) sit preferentially on the sense strand, (ii) stall polymerases, (iii) can resist or mimic bisulfite behavior, and (iv) vanish on amplification. Extraction-induced damage is also strand-biased if it tracks ssDNA exposure.

**E. R-loop / secondary-structure confounder.** Non-denaturing bisulfite accessibility is a standard *R-loop footprint* readout precisely because the displaced non-template (sense) strand is single-stranded (PMC7669279; elifesciences.org/articles/65146). The polarity here is nominally opposite (ssDNA is normally *more* converted), but structured ssDNA — hairpins, G4s, stem-loops — is a well-documented cause of **incomplete conversion and false non-CpG "methylation"** (benchchem technical notes; PLOS ONE 10.1371/journal.pone.0322539), and the same structures stall polymerases and perturb nanopore signal. A structure-based explanation could in principle produce all three signatures (PacBio stalls, bisulfite resistance, nanopore error) with the same strand polarity and the same disappearance upon amplification. Whether CTT/CTC-rich pyrimidine tracts are plausible structure formers is an open, testable question.

**F. Bisulfite conversion-efficiency confounding.** Reported CHH "methylation" of 0.4–0.6% is in the same range as typical incomplete-conversion backgrounds. If conversion failure is non-uniform across molecules (DNA quality, re-annealing, tagmentation strand displacement; PLOS ONE above), and if coverage/fragmentation is strand-asymmetric in transcribed regions, a 2–4× strand ratio at a specific dinucleotide is not obviously beyond artifact range.

**G. Nanopore-specific circularity and model asymmetry.** Basecaller k-mer models are intrinsically strand-asymmetric (the two strands present different k-mers to the pore), so "excess error on sense strand" has a non-biological baseline. Additionally, the resistant sites were *selected* by bisulfite behavior, which may enrich for sites that are hard to map/call for shared sequence reasons. Here the page's own preregistered threshold (≥30) was met in analysis 1 (59) but not analysis 3 (22), and analysis 2 used different sites — i.e., the nanopore replication is partial at best.

**H. Contamination and non-axenic culture.** *E. huxleyi* cultures commonly carry bacteria and EhV; bacterial genomes are rich in 6mA/4mC/unusual bases. This is only a partial concern because reads were anchored to exons/transcripts, but cross-mapping of conserved regions and of viral or symbiont sequence should be excluded explicitly.

**I. Multiplicity / garden of forking paths.** Many species, several motifs (CTT, CTC, TCT), multiple analysis variants, and at least one post hoc filter. The cross-species section is internally heterogeneous: four close haptophyte relatives show *no* signal while distant Euglena and dinoflagellates do, and the strongest motif differs (TCT vs CTT). A pattern that fails in the nearest relatives but appears in distant lineages is more consistent with a method-dependent artifact (library type, polymerase, read length, genome repeat content) than with a conserved mark — though it is also consistent with rapid evolutionary turnover.

## 2. Internal tensions worth resolving

- **Quantitative mismatch:** bisulfite implies only ~⅓–½ the density of modified bases that stalls imply. Either readout is miscalibrated, or they measure different things.
- **Nucleosome localization:** resistant sites concentrate ~35 nt past nucleosome centers, not in linkers. This is surprising for an enzymatic mark but entirely expected for an *accessibility/structure* artifact, since nucleosome occupancy is partly predicted from sequence. How "inferred nucleosome centers" were derived matters a lot; if inferred from sequence or from MNase (which has A/T cleavage bias), this is circular.
- **Template strand may also be marked:** template-strand PacBio rates were ~2× cDNA in two of three estimates, which weakens the "strand-specific" framing toward "strand-biased."
- **Euglena:** the bias disappears when all insertions are counted, and one "amplified" run retains it. Both cut against the modified-base model.

## 3. Falsifiable predictions

The conjecture is attractive because it makes sharp, orthogonal predictions. Ordered by discriminating power:

1. **Direct chemistry.** Hydrolysed genomic DNA analysed by LC-MS/MS should show a nucleoside peak of non-canonical mass, at abundance consistent with the ~1% site-level estimates, absent from PCR-amplified DNA. My search found **no published LC-MS/MS of modified bases in *E. huxleyi*** (searches returned only proteomics work: mdpi.com/1420-3049/25/13/3028, mdpi.com/1420-3049/26/7/2027). This is the single most decisive missing experiment, and a null result at the predicted abundance would falsify the base hypothesis while leaving damage/structure explanations standing.
2. **Amplification rescue on the same molecules.** Whole-genome amplification of the *same native genomic DNA* (not cDNA), sequenced on the same instrument/chemistry, must abolish the sense-strand stall excess. If it persists, the signal is sequence/structure-driven.
3. **Synthetic reconstruction.** Unmodified synthetic duplexes containing the exact native 7-mers, sequenced identically, must show *no* strand asymmetry. If they do, A-composition artifact is confirmed.
4. **Denaturation/structure controls.** Bisulfite resistance should be unaffected by conditions that destroy secondary structure (fragmentation, elevated denaturation, formamide) if it reflects a covalent mark; it should shrink markedly if it reflects structure. Non-denaturing vs denaturing bisulfite should diverge in an informative way (R-loop logic, PMC7669279).
5. **Damage discrimination.** Treatment with repair enzymes/glycosylases, or comparison of actively transcribed vs transcriptionally silenced conditions, should leave a true mark unchanged but erase transcription-coupled damage. Prediction under the mark model: the signal survives transcriptional inhibition over short timescales; under the damage model, it decays.
6. **Transcription-dependence.** If transcription guides the mark, signal strength should scale with expression level and should shift when a gene's orientation is experimentally reversed; if it instead accumulates where DNA goes unread, the correlation should be flat or inverted. These are opposite, cleanly separable predictions.
7. **Independent platform without bisulfite or basecaller circularity.** Antibody/affinity enrichment, or a modification-sensitive restriction/enzyme-based assay, should enrich the same sense-strand CTT/CTC sites.
8. **Enzyme genetics.** If the glycosyltransferase candidate makes the mark, its disruption should abolish the signal; reported results across three symbiont lines are currently 1 negative-as-predicted, 1 negative-as-predicted, 1 inconclusive — too thin to weigh.
9. **Blinded re-analysis with pre-registered filters.** Re-run with the A-rich filter fixed in advance (or removed), with orientation assigned poly(A)-blind, and with 20–200 nt flanking composition matched between strands.

## 4. Key uncertainties / missing information

- No direct chemical identification of any base; the entire case is indirect (polymerase behaviour and bisulfite behaviour), as the catalog source itself states.
- Replication is largely within-lab/within-dataset; counts are small in places (10 template-strand insertions; 1.2 expected cDNA insertions — Poisson intervals here are wide and bootstrap behaviour at such counts is fragile).
- Provenance and quality of public runs (DNA extraction method, age, storage, culture axenicity) are unknown to me and strongly affect the damage hypothesis.
- How nucleosome centers were inferred is unstated in the page text.
- I could not verify any reference or any number.

## 5. Research questions I would prioritize

1. Is there a mass-spectrometric signature of a non-canonical nucleoside at the predicted abundance, and is it lost on amplification?
2. Does whole-genome-amplified native DNA (the correct control) abolish the stall asymmetry?
3. Can unmodified synthetic templates with matched composition reproduce the asymmetry?
4. Is bisulfite resistance structure-dependent or covalent-mark-dependent?
5. Does the signal track transcription in direction, magnitude, and time — and does it respond to transcription-coupled repair perturbation?
6. Why do the four closest haptophyte relatives lack the signal while distant lineages show it with a different motif — turnover, or assay dependence?

## 6. Safety, ethics, expert review

No biosafety concerns beyond routine algal culture and standard handling of sodium bisulfite (a hazardous reagent); no human-subjects or dual-use dimension. I have deliberately kept suggestions conceptual rather than giving protocols. This assessment needs review by specialists in long-read sequencing error modes, DNA modification mass spectrometry, and R-loop biology, and the core claim needs independent re-analysis of the public data before it is treated as more than a hypothesis. Human review required.

### researcher_3

I'll check what tools are available to verify any of the cited literature before assessing.
## Assessment

**What I actually did.** Only one tool was available to me: a `web_search` wrapper that returns AI-written summaries with URL citations. I used it four times (E. huxleyi/Gephyrocapsa methylation; PacBio insertion-error artifacts; Xue et al. 2019 algal TET; de novo modification detection with WGA controls + LC-MS/MS). I had **no access to SRA, the read data, genome assemblies, or any compute**; I ran no analyses and did not reproduce any statistic on the conjecture page. The search summaries are themselves secondary and partly drawn from low-quality commercial/blog domains (e.g., cd-genomics, zubairkhalid.com), so I treat them as weak corroboration of general method facts, not as evidence about Emiliania. Everything from the conjecture page is unverified context.

**Partial external corroboration (weak).** A G3 paper on *Gephyrocapsa huxleyi* WGBS integrating methylation and expression exists (https://academic.oup.com/g3journal/article/16/7/jkag076/8688203), consistent with reference [7]; I could not verify the specific 0.4–0.6% CHH figure. Xue et al. 2019 (5-glyceryl-methylcytosine via the algal TET homologue CMD1 in *Chlamydomonas*) is confirmed as real (https://www.nature.com/articles/s41586-019-1160-0.pdf) and is a concrete precedent for an unusual algal cytosine derivative. That PacBio polymerase kinetics are perturbed by modified bases is standard (ref [5]; also summarized at https://www.cd-genomics.com/resourse-auditing-pacbio-modification-calls.html), as is the fact that CLR subreads are indel-dominated at ~10–15% error, which is exactly why long-insertion counts are artifact-prone.

## Key uncertainties

1. **Artifact vs. chemistry.** Long A-rich insertions in CLR subreads can arise from loading/adapter issues, soft-clipping, missing-adapter chimeras, and local polymerase slippage. The cDNA control removes *PCR-erasable* causes but confounds library chemistry, instrument, fragment length, and template type with modification status. The A-rich filter was post hoc — a serious multiple-comparisons concern given the strand ratio was computed on the same data.
2. **Alternative causes of strand asymmetry.** Transcription-coupled DNA damage/abasic sites, R-loop-associated ssDNA chemistry, and transcription-associated deamination (ref [6]) all predict sense-strand excess and all vanish on amplification. Bisulfite "resistance" is also generated by ssDNA secondary structure and incomplete conversion, which are themselves transcription- and nucleosome-correlated — potentially explaining the unexpected nucleosome-centre enrichment without any new base.
3. **Which base, which strand position.** PacBio insertions cannot localize the lesion to the C rather than the adjacent T; modified thymines (5hmU, base J; refs [10][11]) remain live alternatives, especially for the TCT-motif dinoflagellate signals, which may be a different phenomenon entirely.
4. **Internal quantitative inconsistency.** Bisulfite resistance implies ~⅓–½ the modified-base density inferred from stalls; the template strand shows ~2× cDNA stall rate in two of three estimates (so "sense-strand-only" may be wrong); the nanopore test met its pre-set threshold in only one of three analyses.
5. **Phylogenetic incoherence.** Four close haptophyte relatives lack the signal while distant Euglena and dinoflagellates show something — more consistent with a sequencing/library-batch or lifestyle-correlated artifact than with a conserved enzymatic mark, unless the mark is genuinely lineage-restricted.
6. **Strand annotation.** Sense-strand assignment depends on transcript references from a *different strain*; mis-oriented or antisense-transcribed loci would dilute, not create, bias — but overlapping/antisense genes and unannotated transcription could bias the "template" control.

## High-level computational analyses I would propose

- **Orthogonal kinetic signal, not insertions.** Re-analyse the native PacBio data using interpulse duration ratios against an amplified-DNA kinetic control (the canonical SMRT approach, ref [5]) rather than insertion CIGARs. If a real modified base exists, IPD excursions should localize to a specific base within C-T and should correlate site-by-site with bisulfite resistance. This is the single most informative reuse of existing data.
- **Batch/confounder decomposition.** Model insertion rate as a function of strand, 7-mer, ZMW, read position, polymerase version, movie time, GC/homopolymer context, and expression level. Key test: does the sense-strand excess survive conditioning on local transcription level and on per-ZMW covariates? A damage/deamination model predicts strong expression dependence; an enzymatic mark may not.
- **Negative-control strand definitions.** Repeat the analysis on intergenic regions, on genes with bidirectional/antisense transcription, and with randomly permuted gene orientations. Orientation permutation gives a calibrated null for the 24-fold ratio that neither 7-mer matching nor Poisson intervals provide.
- **Nanopore de novo signal comparison against a matched WGA control** (Tombo `level_sample_compare`/Remora-style anomaly detection; https://github.com/nanoporetech/tombo, https://www.nature.com/articles/s41467-024-51639-5). Current nanopore evidence uses bisulfite-resistant sites as proxies; a native-vs-WGA current-level comparison on the same flow cell chemistry is far stronger and motif-agnostic. Report effect sizes per k-mer and check whether the implicated signal shift is distinguishable from 5mC's known shift.
- **Pre-registered, held-out replication.** Lock the A-rich filter, thresholds and motif definition, then test on datasets not used for discovery (e.g., the second isolate and any newly generated runs). Report the full analysis grid, not the best cell.
- **Comparative genomics of candidate writers.** Systematically search haptophyte and dinoflagellate proteomes for TET/JBP-like 2OG-Fe(II) dioxygenases, glycosyltransferases (the coral-symbiont candidate), and DNMT families; test whether presence/absence of candidate genes tracks the strand signal across the species already surveyed. The reported disrupted-glycosyltransferase lines are the most falsifiable lead on the page.
- **Damage-signature discrimination.** Compare stall/resistance positions against ssDNA-exposure predictors (R-loop propensity, transcription bubble occupancy) and against strand-asymmetric substitution patterns in population or strain data: a damage origin should leave evolutionary C→T asymmetry (ref [6]); a reversible epigenetic mark should not.

## Missing public data (explicitly)

- **No native-vs-WGA genomic DNA pair for Emiliania on the same platform/chemistry.** The cDNA comparison is not a substitute. This is the most important gap.
- **No nucleoside-level mass spectrometry** (LC-MS/MS) of Emiliania DNA, which is the only way to establish that an unknown base exists at all and to assign a mass/formula (see https://pmc.ncbi.nlm.nih.gov/articles/PMC11928337/). Reported CHH-like abundances imply the modification would be rare, so sensitivity is a real constraint.
- **No raw nanopore signal (POD5/FAST5) openly paired with matched WGA controls** for the Emiliania strains cited; basecall-error analyses alone cannot separate 5mC from a novel base.
- **No strand-resolved orthogonal mapping** (e.g., enzymatic or affinity-based single-strand-resolved mapping) independent of bisulfite chemistry.
- **No matched RNA-seq/nascent-transcription data from the same cultures** as the PacBio/bisulfite runs, so transcription-coupled explanations cannot be tested quantitatively.
- **No high-quality chromosome-level reference and gene annotation for the exact strains sequenced**; sense-strand calls rest on cross-strain transcript references.
- **Code and intermediate call sets** for the custom insertion counter are not described as publicly released; independent reimplementation is currently impossible.

## Research questions, roughly in priority order

1. Does the sense-strand excess survive a same-chemistry native-vs-WGA genomic comparison, and does it appear in PacBio IPD rather than only in insertion CIGARs?
2. Does LC-MS/MS detect any non-canonical nucleoside in Emiliania DNA beyond 5mC, at an abundance compatible with the inferred site density? If not, the conjecture is largely falsified.
3. Is the modified position the C or the adjacent T? (Determines whether this relates to base-J-like thymine chemistry or to a new cytosine derivative.)
4. Is the signal transcription-dependent? Does it scale with expression, change on transcriptional shutdown or across the haploid/diploid life-cycle stages, and does it show the evolutionary substitution asymmetry expected of damage?
5. Is the template strand genuinely unmarked, or marked at lower density? The current data are ambiguous and this determines whether "strand-specific" is even the right framing.
6. Which enzyme writes it? Does disrupting the candidate glycosyltransferase in a tractable symbiont line abolish the bias (the page's own strongest causal lead)?
7. Are the Euglena/dinoflagellate TCT signals the same mark or a distinct one? Treat as a separate conjecture until motif and chemistry match.

## Caveats, safety and review

The follow-ups proposed on the page (one-way transcription barrier; transcription-guided writing/erasure) are mechanistically plausible but entirely speculative — no evidence presented bears on either. I have deliberately kept suggestions at the level of analysis design and data gaps rather than wet-lab protocols. Work on coral symbionts involves field/permitting and biodiversity (Nagoya Protocol) considerations; any claim of a novel DNA base warrants chemistry/mass-spectrometry expert review and independent replication before publication. **Human expert review is required**, particularly by a long-read sequencing methods specialist who can audit the insertion-calling code and the post hoc A-rich filter.

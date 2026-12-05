# IntelliVoice

## Problem statement: Voice-Driven Agentic Workflow Automation

Many business operations still depend on manual, multi-step processes: updating a ledger, logging a
field visit, booking a service, filing a claim, recording a delivery, capturing a compliance check.
In India, a large share of these instructions and updates arrive as spoken input in regional
languages or mixed-language speech, often on a phone, in noisy and imperfect conditions.

A single spoken request may need to be understood, validated, checked against business rules,
matched with other data, written into one or more systems, approved by a person and confirmed back
to the user. Done manually, this is slow, inconsistent and error-prone. As volumes grow and
contributions span many languages, it becomes difficult to scale.

The opportunity goes beyond transcribing speech. A voice-first agentic workflow can take a spoken
instruction in the language people actually speak and carry it through to a completed business
transaction, with a human involved only where judgment or approval is needed.

## Our solution: AgentForge + ClaimsIntel

To solve this, we introduce **AgentForge** and **ClaimsIntel**.

**AgentForge** turns how a business already works into an executable workflow.
- Reads a process manual and drafts the steps, rules and tools of the workflow.
- Interviews the subject-matter expert (by voice) to fill gaps the manual leaves open.
- Lets a person review and approve the result, then exports a signed workflow package.

**ClaimsIntel** runs that workflow on real requests.
- Imports a verified workflow package and applies its rules to each incoming claim.
- Takes the claim by voice or form, checks it against policy and data, and returns a verdict with an explanation.
- Routes risky or ambiguous cases to a human for approval, and confirms the outcome back to the user.


```
AgentForge/{backend,frontend}   ClaimsIntel/{backend,frontend}   landing/
packages/ (schema, fixtures)    scripts/    deploy/    docs/    .github/
```


Thank you

- Team IntelliVoice

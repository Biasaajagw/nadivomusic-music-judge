# Nadivo Music Judge

A GenLayer Intelligent Contract that classifies the sentiment of a natural-language music review as POSITIVE, NEGATIVE, or MIXED.

## How it works
- judge_review(song_title, review_text) asks an LLM via gl.nondet.exec_prompt to classify the review.
- Validators must agree on the exact verdict word through the Equivalence Principle (gl.eq_principle.strict_eq), so the subjective judgment becomes on-chain consensus.
- The agreed verdict is stored on-chain and readable via get_last_result().

## Why an Intelligent Contract
A regular smart contract cannot read or interpret a free-text review. MusicJudge uses GenLayer's native LLM access and validator consensus to turn subjective human language into a deterministic on-chain result, without any oracle.

Built for the Nadivo music channel (@NadivoMusic on YouTube).

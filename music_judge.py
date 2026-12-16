# { "Depends": "py-genlayer:1jb45aa8ynh2a9c9xn3b7qqh8sm5q93hwfp7jqmwsfhh8jpz09h6" }

from genlayer import *


class MusicJudge(gl.Contract):
    last_result: str

    def __init__(self, initial_result: str):
        self.last_result = initial_result

    @gl.public.write
    def judge_review(self, song_title: str, review_text: str) -> None:
        def ask():
            prompt = (
                "Classify the sentiment of this music review. "
                "Answer exactly one word: POSITIVE, NEGATIVE, or MIXED. "
                "Song: " + song_title + ". Review: " + review_text
            )
            answer = gl.nondet.exec_prompt(prompt)
            cleaned = answer.strip().upper()
            if "POSITIVE" in cleaned:
                return "POSITIVE"
            if "NEGATIVE" in cleaned:
                return "NEGATIVE"
            return "MIXED"

        verdict = gl.eq_principle.strict_eq(ask)
        self.last_result = song_title + ": " + verdict

    @gl.public.view
    def get_last_result(self) -> str:
        return self.last_result

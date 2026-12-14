
import torch
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

from stage1_spellcheck import correct_spelling
from stage3_validation import validate_correction


# ==========================================
# CORRECT - THREE STAGE AI ENGINE
# ==========================================

MODEL_NAME = "jbochi/coedit-base"

PROMPT = "Fix grammatical errors in this sentence: "

MAX_INPUT_LENGTH = 512
MAX_OUTPUT_LENGTH = 180

print("\n======================================")
print("       CORRECT AI SYSTEM")
print("======================================")

print("\nLoading tokenizer...")

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

print("Loading CoEdIT-Base model...")

model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)

model.eval()

print("\nCoEdIT-Base loaded successfully!")
print("Stage 1: Spelling correction       READY")
print("Stage 2: Grammar correction        READY")
print("Stage 3: Output validation         READY")
print("\nCORRECT AI ENGINE IS READY!")
print("======================================\n")


# ==========================================
# GRAMMAR CORRECTION FUNCTION
# ==========================================

def correct_grammar(text):

    if not isinstance(text, str) or not text.strip():
        return "Please enter some text."

    try:

        # ----------------------------------
        # STAGE 1: SPELLING CORRECTION
        # ----------------------------------

        stage1_result = correct_spelling(text.strip())

        if not stage1_result or not stage1_result.strip():
            stage1_result = text.strip()

        # ----------------------------------
        # STAGE 2: AI GRAMMAR CORRECTION
        # ----------------------------------

        input_text = PROMPT + stage1_result

        inputs = tokenizer(
            input_text,
            return_tensors="pt",
            truncation=True,
            max_length=MAX_INPUT_LENGTH
        )

        with torch.inference_mode():

            outputs = model.generate(
                **inputs,
                max_new_tokens=MAX_OUTPUT_LENGTH,
                num_beams=1,
                do_sample=False
            )

        model_result = tokenizer.decode(
            outputs[0],
            skip_special_tokens=True
        ).strip()

        # ----------------------------------
        # STAGE 3: OUTPUT VALIDATION
        # ----------------------------------

        final_result = validate_correction(
            original=text.strip(),
            stage1_text=stage1_result,
            model_output=model_result
        )

        if not final_result or not final_result.strip():
            return stage1_result

        return final_result.strip()

    except Exception as error:

        print("Correction error:", error)

        # If the AI model fails, return the
        # Stage 1 result instead of losing input.

        try:
            return correct_spelling(text.strip())
        except Exception:
            return "Something went wrong while correcting the text."


# ==========================================
# TEST CORRECT AI ENGINE
# ==========================================

if __name__ == "__main__":

    test_sentences = [

        "Tody i went to park and there i saw a dogs. I luved it and wanted to be frnds with it.",

        "I dont know why u havent replied to my message.",

        "Pls tell me when ur coming to college.",

        "I am realy exited about the competition.",

        "I wanted to ask you that can we submit the assignment tomorrow because many students has not completed it yet.",

        "Anisha is working on her python project.",

        "The weather is beautiful today.",

        "Can you please check my project?"

    ]

    print("\n======================================")
    print("       CORRECT - FINAL ENGINE TEST")
    print("======================================")

    for i, sentence in enumerate(test_sentences, start=1):

        print(f"\nTEST {i}")
        print("Original :", sentence)

        result = correct_grammar(sentence)

        print("CORRECT  :", result)

        print("-" * 60)

    print("\nALL TESTS COMPLETED!")

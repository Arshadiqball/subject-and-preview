# subject-and-preview

People writing an email subject and the preview line beside it.

Subject and preview differ. Both stay in length. The topic appears in the subject.

The script is the gate. Claude drafts. The script accepts or rejects. Nothing is sent.

## Install

```bash
npx skills add Arshadiqball/subject-and-preview
```

Manual:

```bash
cp -r skills/subject-and-preview ~/.claude/skills/subject-and-preview
```

## Command

```bash
python skills/subject-and-preview/scripts/check.py check skills/subject-and-preview/examples/input.json
```

## Test

```bash
python -m unittest discover -s tests -v
```

Python 3.11 or newer. The standard library is enough.

## What it does not do

It does not send, post, submit, or log into an account. The last step is a question: ship it, or change it?

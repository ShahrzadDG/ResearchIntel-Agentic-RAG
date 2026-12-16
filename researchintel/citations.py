import re

def check_citations(answer, evidence):
    ids = sorted(set(re.findall(r"\[([^\[\]\n]+:p\d+:c\d+)\]", answer)))
    return {sid: evidence[sid].metadata["url"] if sid in evidence else None for sid in ids}

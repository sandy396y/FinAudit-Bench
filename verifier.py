import json, re

def verify_audit_response(raw_text: str, ground_truth: dict) -> dict:
    match = re.search(r"\{.*\}", raw_text, re.DOTALL)
    if not match:
        return {"passed": False, "num_ok": False, "ids_ok": False, "error": "No JSON"}
    parsed = json.loads(match.group(0))
    pred_num = int(round(float(parsed.get("numeric_answer", -999999))))
    pred_ids = set(str(x).strip().upper() for x in parsed.get("flagged_ids", []))
    true_ids = set(str(x).strip().upper() for x in ground_truth["flagged_ids"])
    num_ok = (pred_num == ground_truth["numeric_answer"])
    ids_ok = (pred_ids == true_ids)
    return {"passed": num_ok and ids_ok, "num_ok": num_ok, "ids_ok": ids_ok, "pred_num": pred_num, "pred_ids": sorted(list(pred_ids))}

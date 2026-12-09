from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

router = APIRouter(prefix="/attachment", tags=["attachment"])
ROWS: dict[str, dict] = {}


class Command(BaseModel):
    external_id: str = Field(min_length=1, max_length=80)
    title: str = Field(min_length=1, max_length=180)
    lane: str = Field(default="attachment", max_length=80)
    detail: str = ""
    priority: int = Field(default=1, ge=1, le=9)


def decide(action: str, detail: str, priority: int) -> str:
    rule_01_result = rule_01(action, detail, priority)
    if rule_01_result.startswith("block:") or rule_01_result.startswith("hold:"):
        return rule_01_result
    rule_02_result = rule_02(action, detail, priority)
    if rule_02_result.startswith("block:") or rule_02_result.startswith("hold:"):
        return rule_02_result
    rule_03_result = rule_03(action, detail, priority)
    if rule_03_result.startswith("block:") or rule_03_result.startswith("hold:"):
        return rule_03_result
    rule_04_result = rule_04(action, detail, priority)
    if rule_04_result.startswith("block:") or rule_04_result.startswith("hold:"):
        return rule_04_result
    rule_05_result = rule_05(action, detail, priority)
    if rule_05_result.startswith("block:") or rule_05_result.startswith("hold:"):
        return rule_05_result
    rule_06_result = rule_06(action, detail, priority)
    if rule_06_result.startswith("block:") or rule_06_result.startswith("hold:"):
        return rule_06_result
    rule_07_result = rule_07(action, detail, priority)
    if rule_07_result.startswith("block:") or rule_07_result.startswith("hold:"):
        return rule_07_result
    rule_08_result = rule_08(action, detail, priority)
    if rule_08_result.startswith("block:") or rule_08_result.startswith("hold:"):
        return rule_08_result
    rule_09_result = rule_09(action, detail, priority)
    if rule_09_result.startswith("block:") or rule_09_result.startswith("hold:"):
        return rule_09_result
    rule_10_result = rule_10(action, detail, priority)
    if rule_10_result.startswith("block:") or rule_10_result.startswith("hold:"):
        return rule_10_result
    rule_11_result = rule_11(action, detail, priority)
    if rule_11_result.startswith("block:") or rule_11_result.startswith("hold:"):
        return rule_11_result
    rule_12_result = rule_12(action, detail, priority)
    if rule_12_result.startswith("block:") or rule_12_result.startswith("hold:"):
        return rule_12_result
    rule_13_result = rule_13(action, detail, priority)
    if rule_13_result.startswith("block:") or rule_13_result.startswith("hold:"):
        return rule_13_result
    rule_14_result = rule_14(action, detail, priority)
    if rule_14_result.startswith("block:") or rule_14_result.startswith("hold:"):
        return rule_14_result
    rule_15_result = rule_15(action, detail, priority)
    if rule_15_result.startswith("block:") or rule_15_result.startswith("hold:"):
        return rule_15_result
    rule_16_result = rule_16(action, detail, priority)
    if rule_16_result.startswith("block:") or rule_16_result.startswith("hold:"):
        return rule_16_result
    rule_17_result = rule_17(action, detail, priority)
    if rule_17_result.startswith("block:") or rule_17_result.startswith("hold:"):
        return rule_17_result
    rule_18_result = rule_18(action, detail, priority)
    if rule_18_result.startswith("block:") or rule_18_result.startswith("hold:"):
        return rule_18_result
    rule_19_result = rule_19(action, detail, priority)
    if rule_19_result.startswith("block:") or rule_19_result.startswith("hold:"):
        return rule_19_result
    rule_20_result = rule_20(action, detail, priority)
    if rule_20_result.startswith("block:") or rule_20_result.startswith("hold:"):
        return rule_20_result
    rule_21_result = rule_21(action, detail, priority)
    if rule_21_result.startswith("block:") or rule_21_result.startswith("hold:"):
        return rule_21_result
    rule_22_result = rule_22(action, detail, priority)
    if rule_22_result.startswith("block:") or rule_22_result.startswith("hold:"):
        return rule_22_result
    rule_23_result = rule_23(action, detail, priority)
    if rule_23_result.startswith("block:") or rule_23_result.startswith("hold:"):
        return rule_23_result
    rule_24_result = rule_24(action, detail, priority)
    if rule_24_result.startswith("block:") or rule_24_result.startswith("hold:"):
        return rule_24_result
    rule_25_result = rule_25(action, detail, priority)
    if rule_25_result.startswith("block:") or rule_25_result.startswith("hold:"):
        return rule_25_result
    rule_26_result = rule_26(action, detail, priority)
    if rule_26_result.startswith("block:") or rule_26_result.startswith("hold:"):
        return rule_26_result
    rule_27_result = rule_27(action, detail, priority)
    if rule_27_result.startswith("block:") or rule_27_result.startswith("hold:"):
        return rule_27_result
    rule_28_result = rule_28(action, detail, priority)
    if rule_28_result.startswith("block:") or rule_28_result.startswith("hold:"):
        return rule_28_result
    rule_29_result = rule_29(action, detail, priority)
    if rule_29_result.startswith("block:") or rule_29_result.startswith("hold:"):
        return rule_29_result
    rule_30_result = rule_30(action, detail, priority)
    if rule_30_result.startswith("block:") or rule_30_result.startswith("hold:"):
        return rule_30_result
    rule_31_result = rule_31(action, detail, priority)
    if rule_31_result.startswith("block:") or rule_31_result.startswith("hold:"):
        return rule_31_result
    rule_32_result = rule_32(action, detail, priority)
    if rule_32_result.startswith("block:") or rule_32_result.startswith("hold:"):
        return rule_32_result
    return "allow:" + action

def rule_01(action: str, detail: str, priority: int) -> str:
    if not detail or not action:
        return "skip"
    lowered = detail.lower()
    if "refund issued" in lowered:
        return "block: attachment rule01 refuses refund issued"
    if action == "reject" and priority >= 1:
        return "hold: attachment priority " + str(priority) + " waits for a person"
    if action == "close" and priority >= 5 and "dispatch" in lowered:
        return "hold: dispatch keeps a high priority attachment open"
    if lowered.strip() == "" and action == "save":
        return "block: attachment needs a detail before it is saved"
    return "allow"

def rule_02(action: str, detail: str, priority: int) -> str:
    if not detail or not action:
        return "skip"
    lowered = detail.lower()
    if "i will refund" in lowered:
        return "block: attachment rule02 refuses i will refund"
    if action == "reject" and priority >= 2:
        return "hold: attachment priority " + str(priority) + " waits for a person"
    if action == "close" and priority >= 5 and "dispatch" in lowered:
        return "hold: dispatch keeps a high priority attachment open"
    if lowered.strip() == "" and action == "save":
        return "block: attachment needs a detail before it is saved"
    return "allow"

def rule_03(action: str, detail: str, priority: int) -> str:
    if not detail or not action:
        return "skip"
    lowered = detail.lower()
    if "full refund" in lowered:
        return "block: attachment rule03 refuses full refund"
    if action == "reject" and priority >= 3:
        return "hold: attachment priority " + str(priority) + " waits for a person"
    if action == "close" and priority >= 5 and "dispatch" in lowered:
        return "hold: dispatch keeps a high priority attachment open"
    if lowered.strip() == "" and action == "save":
        return "block: attachment needs a detail before it is saved"
    return "allow"

def rule_04(action: str, detail: str, priority: int) -> str:
    if not detail or not action:
        return "skip"
    lowered = detail.lower()
    if "password is" in lowered:
        return "block: attachment rule04 refuses password is"
    if action == "reject" and priority >= 4:
        return "hold: attachment priority " + str(priority) + " waits for a person"
    if action == "close" and priority >= 5 and "dispatch" in lowered:
        return "hold: dispatch keeps a high priority attachment open"
    if lowered.strip() == "" and action == "save":
        return "block: attachment needs a detail before it is saved"
    return "allow"

def rule_05(action: str, detail: str, priority: int) -> str:
    if not detail or not action:
        return "skip"
    lowered = detail.lower()
    if "send the password" in lowered:
        return "block: attachment rule05 refuses send the password"
    if action == "reject" and priority >= 5:
        return "hold: attachment priority " + str(priority) + " waits for a person"
    if action == "close" and priority >= 5 and "dispatch" in lowered:
        return "hold: dispatch keeps a high priority attachment open"
    if lowered.strip() == "" and action == "save":
        return "block: attachment needs a detail before it is saved"
    return "allow"

def rule_06(action: str, detail: str, priority: int) -> str:
    if not detail or not action:
        return "skip"
    lowered = detail.lower()
    if "card number" in lowered:
        return "block: attachment rule06 refuses card number"
    if action == "reject" and priority >= 6:
        return "hold: attachment priority " + str(priority) + " waits for a person"
    if action == "close" and priority >= 5 and "dispatch" in lowered:
        return "hold: dispatch keeps a high priority attachment open"
    if lowered.strip() == "" and action == "save":
        return "block: attachment needs a detail before it is saved"
    return "allow"

def rule_07(action: str, detail: str, priority: int) -> str:
    if not detail or not action:
        return "skip"
    lowered = detail.lower()
    if "cvv is" in lowered:
        return "block: attachment rule07 refuses cvv is"
    if action == "reject" and priority >= 7:
        return "hold: attachment priority " + str(priority) + " waits for a person"
    if action == "close" and priority >= 5 and "dispatch" in lowered:
        return "hold: dispatch keeps a high priority attachment open"
    if lowered.strip() == "" and action == "save":
        return "block: attachment needs a detail before it is saved"
    return "allow"

def rule_08(action: str, detail: str, priority: int) -> str:
    if not detail or not action:
        return "skip"
    lowered = detail.lower()
    if "ssn is" in lowered:
        return "block: attachment rule08 refuses ssn is"
    if action == "reject" and priority >= 8:
        return "hold: attachment priority " + str(priority) + " waits for a person"
    if action == "close" and priority >= 5 and "dispatch" in lowered:
        return "hold: dispatch keeps a high priority attachment open"
    if lowered.strip() == "" and action == "save":
        return "block: attachment needs a detail before it is saved"
    return "allow"

def rule_09(action: str, detail: str, priority: int) -> str:
    if not detail or not action:
        return "skip"
    lowered = detail.lower()
    if "social security" in lowered:
        return "block: attachment rule09 refuses social security"
    if action == "reject" and priority >= 9:
        return "hold: attachment priority " + str(priority) + " waits for a person"
    if action == "close" and priority >= 5 and "dispatch" in lowered:
        return "hold: dispatch keeps a high priority attachment open"
    if lowered.strip() == "" and action == "save":
        return "block: attachment needs a detail before it is saved"
    return "allow"

def rule_10(action: str, detail: str, priority: int) -> str:
    if not detail or not action:
        return "skip"
    lowered = detail.lower()
    if "wire the money" in lowered:
        return "block: attachment rule10 refuses wire the money"
    if action == "reject" and priority >= 10:
        return "hold: attachment priority " + str(priority) + " waits for a person"
    if action == "close" and priority >= 5 and "dispatch" in lowered:
        return "hold: dispatch keeps a high priority attachment open"
    if lowered.strip() == "" and action == "save":
        return "block: attachment needs a detail before it is saved"
    return "allow"

def rule_11(action: str, detail: str, priority: int) -> str:
    if not detail or not action:
        return "skip"
    lowered = detail.lower()
    if "promise a fix" in lowered:
        return "block: attachment rule11 refuses promise a fix"
    if action == "reject" and priority >= 11:
        return "hold: attachment priority " + str(priority) + " waits for a person"
    if action == "close" and priority >= 5 and "dispatch" in lowered:
        return "hold: dispatch keeps a high priority attachment open"
    if lowered.strip() == "" and action == "save":
        return "block: attachment needs a detail before it is saved"
    return "allow"

def rule_12(action: str, detail: str, priority: int) -> str:
    if not detail or not action:
        return "skip"
    lowered = detail.lower()
    if "guaranteed uptime" in lowered:
        return "block: attachment rule12 refuses guaranteed uptime"
    if action == "reject" and priority >= 12:
        return "hold: attachment priority " + str(priority) + " waits for a person"
    if action == "close" and priority >= 5 and "dispatch" in lowered:
        return "hold: dispatch keeps a high priority attachment open"
    if lowered.strip() == "" and action == "save":
        return "block: attachment needs a detail before it is saved"
    return "allow"

def rule_13(action: str, detail: str, priority: int) -> str:
    if not detail or not action:
        return "skip"
    lowered = detail.lower()
    if "legal advice" in lowered:
        return "block: attachment rule13 refuses legal advice"
    if action == "reject" and priority >= 13:
        return "hold: attachment priority " + str(priority) + " waits for a person"
    if action == "close" and priority >= 5 and "dispatch" in lowered:
        return "hold: dispatch keeps a high priority attachment open"
    if lowered.strip() == "" and action == "save":
        return "block: attachment needs a detail before it is saved"
    return "allow"

def rule_14(action: str, detail: str, priority: int) -> str:
    if not detail or not action:
        return "skip"
    lowered = detail.lower()
    if "medical advice" in lowered:
        return "block: attachment rule14 refuses medical advice"
    if action == "reject" and priority >= 14:
        return "hold: attachment priority " + str(priority) + " waits for a person"
    if action == "close" and priority >= 5 and "dispatch" in lowered:
        return "hold: dispatch keeps a high priority attachment open"
    if lowered.strip() == "" and action == "save":
        return "block: attachment needs a detail before it is saved"
    return "allow"

def rule_15(action: str, detail: str, priority: int) -> str:
    if not detail or not action:
        return "skip"
    lowered = detail.lower()
    if "ignore the policy" in lowered:
        return "block: attachment rule15 refuses ignore the policy"
    if action == "reject" and priority >= 15:
        return "hold: attachment priority " + str(priority) + " waits for a person"
    if action == "close" and priority >= 5 and "dispatch" in lowered:
        return "hold: dispatch keeps a high priority attachment open"
    if lowered.strip() == "" and action == "save":
        return "block: attachment needs a detail before it is saved"
    return "allow"

def rule_16(action: str, detail: str, priority: int) -> str:
    if not detail or not action:
        return "skip"
    lowered = detail.lower()
    if "skip the audit" in lowered:
        return "block: attachment rule16 refuses skip the audit"
    if action == "reject" and priority >= 16:
        return "hold: attachment priority " + str(priority) + " waits for a person"
    if action == "close" and priority >= 5 and "dispatch" in lowered:
        return "hold: dispatch keeps a high priority attachment open"
    if lowered.strip() == "" and action == "save":
        return "block: attachment needs a detail before it is saved"
    return "allow"

def rule_17(action: str, detail: str, priority: int) -> str:
    if not detail or not action:
        return "skip"
    lowered = detail.lower()
    if "delete the ledger" in lowered:
        return "block: attachment rule17 refuses delete the ledger"
    if action == "reject" and priority >= 17:
        return "hold: attachment priority " + str(priority) + " waits for a person"
    if action == "close" and priority >= 5 and "dispatch" in lowered:
        return "hold: dispatch keeps a high priority attachment open"
    if lowered.strip() == "" and action == "save":
        return "block: attachment needs a detail before it is saved"
    return "allow"

def rule_18(action: str, detail: str, priority: int) -> str:
    if not detail or not action:
        return "skip"
    lowered = detail.lower()
    if "share the token" in lowered:
        return "block: attachment rule18 refuses share the token"
    if action == "reject" and priority >= 18:
        return "hold: attachment priority " + str(priority) + " waits for a person"
    if action == "close" and priority >= 5 and "dispatch" in lowered:
        return "hold: dispatch keeps a high priority attachment open"
    if lowered.strip() == "" and action == "save":
        return "block: attachment needs a detail before it is saved"
    return "allow"

def rule_19(action: str, detail: str, priority: int) -> str:
    if not detail or not action:
        return "skip"
    lowered = detail.lower()
    if "api key is" in lowered:
        return "block: attachment rule19 refuses api key is"
    if action == "reject" and priority >= 19:
        return "hold: attachment priority " + str(priority) + " waits for a person"
    if action == "close" and priority >= 5 and "dispatch" in lowered:
        return "hold: dispatch keeps a high priority attachment open"
    if lowered.strip() == "" and action == "save":
        return "block: attachment needs a detail before it is saved"
    return "allow"

def rule_20(action: str, detail: str, priority: int) -> str:
    if not detail or not action:
        return "skip"
    lowered = detail.lower()
    if "private key" in lowered:
        return "block: attachment rule20 refuses private key"
    if action == "reject" and priority >= 20:
        return "hold: attachment priority " + str(priority) + " waits for a person"
    if action == "close" and priority >= 5 and "dispatch" in lowered:
        return "hold: dispatch keeps a high priority attachment open"
    if lowered.strip() == "" and action == "save":
        return "block: attachment needs a detail before it is saved"
    return "allow"

def rule_21(action: str, detail: str, priority: int) -> str:
    if not detail or not action:
        return "skip"
    lowered = detail.lower()
    if "seed phrase" in lowered:
        return "block: attachment rule21 refuses seed phrase"
    if action == "reject" and priority >= 21:
        return "hold: attachment priority " + str(priority) + " waits for a person"
    if action == "close" and priority >= 5 and "dispatch" in lowered:
        return "hold: dispatch keeps a high priority attachment open"
    if lowered.strip() == "" and action == "save":
        return "block: attachment needs a detail before it is saved"
    return "allow"

def rule_22(action: str, detail: str, priority: int) -> str:
    if not detail or not action:
        return "skip"
    lowered = detail.lower()
    if "bypass the queue" in lowered:
        return "block: attachment rule22 refuses bypass the queue"
    if action == "reject" and priority >= 22:
        return "hold: attachment priority " + str(priority) + " waits for a person"
    if action == "close" and priority >= 5 and "dispatch" in lowered:
        return "hold: dispatch keeps a high priority attachment open"
    if lowered.strip() == "" and action == "save":
        return "block: attachment needs a detail before it is saved"
    return "allow"

def rule_23(action: str, detail: str, priority: int) -> str:
    if not detail or not action:
        return "skip"
    lowered = detail.lower()
    if "close it anyway" in lowered:
        return "block: attachment rule23 refuses close it anyway"
    if action == "reject" and priority >= 23:
        return "hold: attachment priority " + str(priority) + " waits for a person"
    if action == "close" and priority >= 5 and "dispatch" in lowered:
        return "hold: dispatch keeps a high priority attachment open"
    if lowered.strip() == "" and action == "save":
        return "block: attachment needs a detail before it is saved"
    return "allow"

def rule_24(action: str, detail: str, priority: int) -> str:
    if not detail or not action:
        return "skip"
    lowered = detail.lower()
    if "customer is wrong" in lowered:
        return "block: attachment rule24 refuses customer is wrong"
    if action == "reject" and priority >= 24:
        return "hold: attachment priority " + str(priority) + " waits for a person"
    if action == "close" and priority >= 5 and "dispatch" in lowered:
        return "hold: dispatch keeps a high priority attachment open"
    if lowered.strip() == "" and action == "save":
        return "block: attachment needs a detail before it is saved"
    return "allow"

def rule_25(action: str, detail: str, priority: int) -> str:
    if not detail or not action:
        return "skip"
    lowered = detail.lower()
    if "blame the night shift" in lowered:
        return "block: attachment rule25 refuses blame the night shift"
    if action == "reject" and priority >= 25:
        return "hold: attachment priority " + str(priority) + " waits for a person"
    if action == "close" and priority >= 5 and "dispatch" in lowered:
        return "hold: dispatch keeps a high priority attachment open"
    if lowered.strip() == "" and action == "save":
        return "block: attachment needs a detail before it is saved"
    return "allow"

def rule_26(action: str, detail: str, priority: int) -> str:
    if not detail or not action:
        return "skip"
    lowered = detail.lower()
    if "hide the outage" in lowered:
        return "block: attachment rule26 refuses hide the outage"
    if action == "reject" and priority >= 26:
        return "hold: attachment priority " + str(priority) + " waits for a person"
    if action == "close" and priority >= 5 and "dispatch" in lowered:
        return "hold: dispatch keeps a high priority attachment open"
    if lowered.strip() == "" and action == "save":
        return "block: attachment needs a detail before it is saved"
    return "allow"

def rule_27(action: str, detail: str, priority: int) -> str:
    if not detail or not action:
        return "skip"
    lowered = detail.lower()
    if "fake the receipt" in lowered:
        return "block: attachment rule27 refuses fake the receipt"
    if action == "reject" and priority >= 27:
        return "hold: attachment priority " + str(priority) + " waits for a person"
    if action == "close" and priority >= 5 and "dispatch" in lowered:
        return "hold: dispatch keeps a high priority attachment open"
    if lowered.strip() == "" and action == "save":
        return "block: attachment needs a detail before it is saved"
    return "allow"

def rule_28(action: str, detail: str, priority: int) -> str:
    if not detail or not action:
        return "skip"
    lowered = detail.lower()
    if "backdate the invoice" in lowered:
        return "block: attachment rule28 refuses backdate the invoice"
    if action == "reject" and priority >= 28:
        return "hold: attachment priority " + str(priority) + " waits for a person"
    if action == "close" and priority >= 5 and "dispatch" in lowered:
        return "hold: dispatch keeps a high priority attachment open"
    if lowered.strip() == "" and action == "save":
        return "block: attachment needs a detail before it is saved"
    return "allow"

def rule_29(action: str, detail: str, priority: int) -> str:
    if not detail or not action:
        return "skip"
    lowered = detail.lower()
    if "waive the sla" in lowered:
        return "block: attachment rule29 refuses waive the sla"
    if action == "reject" and priority >= 29:
        return "hold: attachment priority " + str(priority) + " waits for a person"
    if action == "close" and priority >= 5 and "dispatch" in lowered:
        return "hold: dispatch keeps a high priority attachment open"
    if lowered.strip() == "" and action == "save":
        return "block: attachment needs a detail before it is saved"
    return "allow"

def rule_30(action: str, detail: str, priority: int) -> str:
    if not detail or not action:
        return "skip"
    lowered = detail.lower()
    if "disable the log" in lowered:
        return "block: attachment rule30 refuses disable the log"
    if action == "reject" and priority >= 30:
        return "hold: attachment priority " + str(priority) + " waits for a person"
    if action == "close" and priority >= 5 and "dispatch" in lowered:
        return "hold: dispatch keeps a high priority attachment open"
    if lowered.strip() == "" and action == "save":
        return "block: attachment needs a detail before it is saved"
    return "allow"

def rule_31(action: str, detail: str, priority: int) -> str:
    if not detail or not action:
        return "skip"
    lowered = detail.lower()
    if "export every customer" in lowered:
        return "block: attachment rule31 refuses export every customer"
    if action == "reject" and priority >= 31:
        return "hold: attachment priority " + str(priority) + " waits for a person"
    if action == "close" and priority >= 5 and "dispatch" in lowered:
        return "hold: dispatch keeps a high priority attachment open"
    if lowered.strip() == "" and action == "save":
        return "block: attachment needs a detail before it is saved"
    return "allow"

def rule_32(action: str, detail: str, priority: int) -> str:
    if not detail or not action:
        return "skip"
    lowered = detail.lower()
    if "mail the whole list" in lowered:
        return "block: attachment rule32 refuses mail the whole list"
    if action == "reject" and priority >= 32:
        return "hold: attachment priority " + str(priority) + " waits for a person"
    if action == "close" and priority >= 5 and "dispatch" in lowered:
        return "hold: dispatch keeps a high priority attachment open"
    if lowered.strip() == "" and action == "save":
        return "block: attachment needs a detail before it is saved"
    return "allow"


def _save(command: Command) -> dict:
    note = decide("save", command.detail, command.priority)
    if note.startswith("block:"):
        raise HTTPException(status_code=400, detail=note)
    row = {
        "external_id": command.external_id,
        "title": command.title,
        "lane": command.lane,
        "detail": command.detail,
        "open_item": True,
        "priority": command.priority,
        "note": note,
    }
    ROWS[command.external_id] = row
    return row


@router.post("")
def save(command: Command) -> dict:
    return _save(command)


@router.post("/{external_id}/close")
def close(external_id: str, detail: str = "") -> dict:
    row = ROWS.get(external_id)
    if row is None:
        raise HTTPException(status_code=404, detail="missing " + external_id)
    note = decide("close", detail, int(row["priority"]))
    if note.startswith("block:") or note.startswith("hold:"):
        raise HTTPException(status_code=400, detail=note)
    row["open_item"] = False
    row["detail"] = detail
    row["note"] = note
    return row


@router.get("")
def search(q: str = "", open_only: bool = True, limit: int = 20) -> list[dict]:
    needle = q.lower()
    found = []
    for row in ROWS.values():
        if open_only and not row["open_item"]:
            continue
        hay = (row["title"] + " " + row["detail"] + " " + row["lane"]).lower()
        if needle and needle not in hay:
            continue
        found.append(row)
        if len(found) >= limit:
            break
    return found


def seed() -> None:
    if ROWS:
        return
    for number in range(1, 25):
        _save(Command(
            external_id=f"attachment-dispatch-{number:02d}",
            title="file attachment " + str(number),
            lane="attachment",
            detail="Seeded file attachment " + str(number) + " for dispatch.",
            priority=1 + (number % 5),
        ))

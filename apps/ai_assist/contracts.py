AI_GENERATE_INPUT_FIELDS = (
    "work_type",
    "title",
    "description_seed",
    "target_reader",
    "tone",
    "post_id",
)

AI_REVIEW_INPUT_FIELDS = (
    "text",
    "goal",
    "post_id",
)


def success_response(mode, result, log=None):
    return {
        "ok": True,
        "mode": mode,
        "result": result,
        "errors": {},
        "log_id": log.pk if log is not None else None,
    }


def error_response(mode, errors):
    return {
        "ok": False,
        "mode": mode,
        "result": {},
        "errors": normalize_errors(errors),
        "log_id": None,
    }


def normalize_errors(errors):
    if hasattr(errors, "get_json_data"):
        return {
            field: [item["message"] for item in field_errors]
            for field, field_errors in errors.get_json_data().items()
        }
    return errors

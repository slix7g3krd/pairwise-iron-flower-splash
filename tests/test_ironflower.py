import pytest
import graphics.ironflower as mod

CASES = [
    ("ifs_emit_accum", (1,)),
    ("ifs_trail_substep", (1,)),
    ("ifs_hue_generation", (1,)),
    ("ifs_exposure_hist", (1,)),
    ("ifs_frame_slot", (1,)),
    ("ifs_replay_axis", (1,)),
    ("load_ironflower", (1,)),
    ("build_ironflower", (1,)),
    ("render_ironflower", (1,)),
    ("validate_ironflower", (1,)),
    ("metrics_ironflower", (1,)),
    ("audit_ironflower", (1,)),
    ("fallback_ironflower", (1,)),
    ("determinism_ironflower", (1,)),
    ("replay_ironflower", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None

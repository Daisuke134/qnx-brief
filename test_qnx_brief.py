from qnx_brief import analyze, brief
LOG = """
ntoaarch64-gcc -Vgcc_ntoaarch64le -o build/life_brief main.c
main.c:42:5: error: 'sched_setscheduler' undeclared (first use in this function)
main.c:17:9: warning: unused variable 'tick'
sensor.c:8:1: error: unknown type name 'pthread_attr_t'
collect2: error: ld returned 1 exit status
"""
a = analyze(LOG)
assert a["status"] == "FAILED" and a["errors"] == 3 and a["warnings"] == 1, a
assert a["targets_built"] == ["build/life_brief"], a
assert a["first_error"]["file"] == "main.c" and a["first_error"]["line"] == 42
assert analyze("all good")["status"] == "CLEAN"
assert "Next action: fix main.c:42" in brief(a)
print("ALL TESTS PASS")

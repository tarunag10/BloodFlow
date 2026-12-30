import json, pathlib, subprocess
app = pathlib.Path(__file__).resolve().parents[1] / "app"
def run(s):
    return json.loads(subprocess.run([str(app),"execute"],input=json.dumps({"steps":s}),text=True,capture_output=True,check=True,timeout=10).stdout)
def step(op,v=0,inputs=None): return {"operation":op,"value":v,"inputs":inputs or []}
r=run([step("constant",7),step("constant",3),step("sum",inputs=[0,1]),step("product",inputs=[1,2]),step("max",inputs=[0,3])])
assert r=={"ok":True,"error":"","order":[0,1,2,3,4],"values":[7,3,10,30,30]},r
assert run([step("sum",inputs=[1]),step("sum",inputs=[0])])["error"]=="cycle"
assert run([step("constant",2**64-1),step("constant",1),step("sum",inputs=[0,1])])["error"]=="sum overflow"
assert run([step("constant",2**64-1),step("constant",2),step("product",inputs=[0,1])])["error"]=="product overflow"
assert run([step("unknown",inputs=[0])])["error"]=="cycle"
assert run([step("unknown")])["error"]=="invalid operation"
print("host integration: real deterministic DAG calculation, cycle and overflow cases passed")

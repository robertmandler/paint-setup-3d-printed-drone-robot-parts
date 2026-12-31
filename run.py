# py run.py still OUT t... | track OUT.json   Runs Blender without opening a window.
import subprocess,sys,os
H=os.path.dirname(os.path.abspath(__file__)); B=r'C:\Program Files\Blender Foundation\Blender 5.0\blender.exe'
p=subprocess.run([B,'-b','--factory-startup','-P',H+r'\scene.py','--',*sys.argv[1:]],cwd=H,capture_output=True,text=True,encoding='utf8',errors='replace',creationflags=0x4000)
L=[x for x in (p.stdout+p.stderr).splitlines() if any(k in x for k in('TIME','Error','error','line ','DONE','N ','Traceback'))and 'Deprec' not in x]; print('\n'.join(L[-40:]))

import subprocess
import shlex
from xml.parsers.expat import model

from typer import prompt


def ollama_generate(prompt, model="llama3.2.1b"):
   """
   Calls local ollama run model with a prompt and returns output text.
   Requires `ollama` binary available in PATH and a local model pulled (e.g., `ollama pull llama3`).
   This implementation sends the prompt via stdin to `ollama run <model>` and returns stdout.
   """
 try:
 # Use subprocess to call ollama run
 proc = subprocess.run(
 ["ollama", "run", model],
 input=prompt.encode('utf-8'),
 stdout=subprocess.PIPE,
 stderr=subprocess.PIPE,
 timeout=20
 )
 out = proc.stdout.decode('utf-8').strip()
 if out:
  return out
  # if no stdout, return stderr as fallback
 err = proc.stderr.decode('utf-8').strip()
 return err or "(no response)"
 except Exception as e:
 return f"Error calling Ollama: {e}"
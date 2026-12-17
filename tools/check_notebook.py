"""Execute the teaching notebook with a new kernel from this Python installation."""
from pathlib import Path
import sys
import nbformat
from nbclient import NotebookClient
from jupyter_client import KernelManager

root = Path(__file__).resolve().parents[1]
path = root / "notebooks" / "allocation.ipynb"
book = nbformat.read(path, as_version=4)
nbformat.validate(book)
manager = KernelManager(kernel_name="python3")
manager.kernel_spec.argv[0] = sys.executable
client = NotebookClient(book, km=manager, timeout=90, record_timing=False)
try:
    client.execute(cwd=str(root))
    nbformat.validate(book)
    if "--save" in sys.argv:
        nbformat.write(book, path)
    print("Notebook verified", sum(c.cell_type == "code" for c in book.cells), "code cells")
finally:
    if manager.has_kernel:
        manager.shutdown_kernel(now=True)

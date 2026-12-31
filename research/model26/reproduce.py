"""Python 3.10+ / numpy / scipy >= 1.12. Documents and previous registration are read only."""
from run import *
from check import runcheck
from stress import stress,rank
if __name__=='__main__':
 print('Python',sys.version,'NumPy',np.__version__,'SciPy',scipy.__version__)
 full();runs();runcheck();stress();rank()
 verify()
 print('All numerical checks completed.')

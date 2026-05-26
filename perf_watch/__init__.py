"""Real-time Python profiler that monitors memory, CPU, I/O bottlenecks and generates flame graphs for optimization"""

from .core import PerfWatch

__all__ = ["PerfWatch"]
__version__ = "1.0.0"

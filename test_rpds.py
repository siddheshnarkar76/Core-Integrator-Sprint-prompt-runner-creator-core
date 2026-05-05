import sys
print('exe', sys.executable)
try:
    import rpds
    print('rpds module:', getattr(rpds, '__file__', getattr(rpds, '__name__', str(rpds))))
    from rpds import HashTrieMap
    print('HashTrieMap OK')
except Exception as e:
    print('IMPORT ERROR:', type(e).__name__, e)
    raise

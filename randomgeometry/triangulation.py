from itertools import combinations


def vertices(F):
    V = set()
    for f in F:
        V.update(f)
    return V


def edges(F):
    E = set()
    for f in F:
        for pair in combinations(f, 2):
            e = frozenset(pair)
            E.add(e)
    return E


def edge_face_incidence(F):
    I = {}
    for f in F:
        for pair in combinations(f, 2):
            e = frozenset(pair)
            if e not in I:
                I[e] = set()
            I[e].add(f)
    return I


def boundary_edges(I):
    E_boundary = set()
    for e in I:
        if len(I[e]) == 1:
            E_boundary.add(e)
    return E_boundary
    
    
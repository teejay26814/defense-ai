from kit import *
import pecas_lagos as PL, plano
def A():
    mundo('lagos_sky', amb='#8C94FF', forca=.72, rot=plano.CLIPES['A'].get('ceu', 60), chao='#C98A6A'); sol(plano.SOL, 4.4, '#FFE2B0', 1.2)
    for n, V, N, F, c, k in PL.merged():
        m = mat(n + c, c, rug=k['rough'], met=k['metal'], emi=k['emit'], esp=.45); o = malha(n, V, F, m, liso=True)
        try: o.data.normals_split_custom_set_from_vertices(N.tolist())
        except Exception as e: print('normals', e)

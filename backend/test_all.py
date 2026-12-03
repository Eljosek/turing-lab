from app.examples import get_by_id
from app.engine import simulate, validate_machine

cases = [
    ('E1_anbn','aabb',True),('E1_anbn','aaabbb',True),('E1_anbn','aab',False),('E1_anbn','',False),
    ('E2_palindromo','0110',True),('E2_palindromo','1001',True),('E2_palindromo','0011',False),('E2_palindromo','010',False),
    ('E3_suma','111+11',True),('E3_suma','1+1',True),
    ('E4_0n1n2n','001122',True),('E4_0n1n2n','000111222',True),('E4_0n1n2n','00112',False),('E4_0n1n2n','00122',False),
]
for mid, inp, exp in cases:
    m = get_by_id(mid)
    v = validate_machine(m)
    r = simulate(m, [inp], 800)
    ok = 'OK' if r['accepted'] == exp else 'FALLO'
    print(ok, mid, repr(inp), '->', r['accepted'], 'esper', exp, 'pasos', r['steps_taken'], 'cintas', r['final_tapes'], 'reason', r['reason'], 'valid', v['valid'], v['errors'][:1] if v['errors'] else '')

print('--- E3 unary demo ---')
for inp in ['111+11', '1+1', '1111+111']:
    m = get_by_id('E3_suma')
    r = simulate(m, [inp], 800)
    print(inp, '=>', r['final_tapes'], 'acept', r['accepted'])

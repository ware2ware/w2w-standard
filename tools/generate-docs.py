# Regenerates docs/en and docs/es from w2w-standard.json: python3 tools/generate-docs.py .
import json, os, sys
R = sys.argv[1]
s = json.load(open(os.path.join(R, 'w2w-standard.json'), encoding='utf-8'))
L = {
 'en': dict(dir='docs/en', msgs='messages.md', fields='fields.md', cl='codelists.md', pit='pitfalls.md',
   t_msgs='Messages', t_fields='Fields', t_cl='Code lists', t_pit='Common pitfalls when mapping warehouse messages',
   sender='Sent by', req='Required', rec='Recommended', eq='Equivalents', defn='Definition', notes='Notes', type='Type', unit='Canonical unit', level='Level', codelist='Code list', inmsgs='Messages', code='Code', name='Name',
   senders={'depositor':'Depositor','warehouse':'Warehouse','both':'Both'}, back='Back to the README', readme='../../README.md',
   gen='Generated from `w2w-standard.json`. Do not edit by hand.', mapnote='Mapping comments are in Spanish in this version; the keys are language-neutral.', allmsgs='all 17 messages', fieldcount='fields', std='Standard', mapping='Mapping', keys='Keys'),
 'es': dict(dir='docs/es', msgs='mensajes.md', fields='campos.md', cl='listas-de-codigos.md', pit='trampas.md',
   t_msgs='Mensajes', t_fields='Campos', t_cl='Listas de códigos', t_pit='Trampas frecuentes al mapear mensajes de almacén',
   sender='Lo envía', req='Obligatorios', rec='Recomendados', eq='Equivalencias', defn='Definición', notes='Notas', type='Tipo', unit='Unidad canónica', level='Nivel', codelist='Lista de códigos', inmsgs='Mensajes', code='Código', name='Nombre',
   senders={'depositor':'Depositante','warehouse':'Almacén','both':'Ambos'}, back='Volver al LEEME', readme='../../LEEME.md',
   gen='Generado a partir de `w2w-standard.json`. No se edita a mano.', mapnote='', allmsgs='los 17 mensajes', fieldcount='campos', std='Norma', mapping='Equivalencia', keys='Claves'),
}
STD = {'x12':'ANSI X12','edifact':'EDIFACT / EANCOM','gs1_xml':'GS1 XML','tradacoms':'TRADACOMS','odette':'Odette','vda':'VDA','sap_ewm':'SAP EWM','oracle_wms_cloud':'Oracle WMS Cloud','d365':'Dynamics 365'}
def esc(x): return (x or '').replace('|','\\|').replace('\n',' ')
for lg, T in L.items():
    d = os.path.join(R, T['dir']); os.makedirs(d, exist_ok=True)
    mname = {m['id']: m['name'][lg] for m in s['messages']}
    # messages
    o = [f"# {T['t_msgs']}\n", f"_{T['gen']}_ [{T['back']}]({T['readme']})\n"]
    for m in s['messages']:
        o.append(f"## {m['name'][lg]} (`{m['id']}`)\n")
        o.append(f"**{T['sender']}:** {T['senders'][m['sender']]}\n")
        o.append(m['definition'][lg] + '\n')
        if m['notes'][lg]: o.append(f"> {m['notes'][lg]}\n")
        o.append(f"**{T['req']}:** " + ', '.join(f'`{x}`' for x in m['required']) + '\n')
        o.append(f"**{T['rec']}:** " + ', '.join(f'`{x}`' for x in m['recommended']) + '\n')
        o.append(f"| {T['std']} | {T['eq']} |\n|---|---|")
        for k, v in m['equivalents'].items(): o.append(f"| {STD.get(k,k)} | {esc(v)} |")
        o.append('')
    open(os.path.join(d, T['msgs']), 'w', encoding='utf-8').write('\n'.join(o))
    # fields
    o = [f"# {T['t_fields']}\n", f"_{T['gen']}_ [{T['back']}]({T['readme']})\n"]
    if T['mapnote']: o.append(f"_{T['mapnote']}_\n")
    for g, gn in s['groups'].items():
        fs = [f for f in s['fields'] if f['group'] == g]
        if not fs: continue
        o.append(f"## {gn[lg]}\n")
        for f in fs:
            o.append(f"### `{f['id']}` · {f['name'][lg]}\n")
            o.append(f['definition'][lg] + '\n')
            meta = [f"{T['type']}: `{f['type']}`", f"{T['level']}: `{f['level']}`"]
            if f['canonical_unit']: meta.append(f"{T['unit']}: {f['canonical_unit']}")
            if f['codelist']: meta.append(f"{T['codelist']}: [`{f['codelist']}`]({T['cl']}#{f['codelist'].replace('_','-')})")
            o.append(' · '.join(meta) + '\n')
            ms = f['messages']
            o.append(f"{T['inmsgs']}: " + (T['allmsgs'] if len(ms) == 17 else ', '.join(mname[x] for x in ms)) + '\n')
            rows = [(STD[k], v.get('text',''), ', '.join(f"`{kk['key']}`" for kk in v.get('keys', []))) for k, v in f['mappings'].items()]
            if rows:
                o.append(f"| {T['std']} | {T['mapping']} | {T['keys']} |\n|---|---|---|")
                for a, b, c in rows: o.append(f"| {a} | {esc(b)} | {c} |")
                o.append('')
            if f['notes'][lg]: o.append(f"> {f['notes'][lg]}\n")
    open(os.path.join(d, T['fields']), 'w', encoding='utf-8').write('\n'.join(o))
    # codelists
    o = [f"# {T['t_cl']}\n", f"_{T['gen']}_ [{T['back']}]({T['readme']})\n"]
    for k, c in s['codelists'].items():
        o.append(f"## {k.replace('_','-')}\n\n`{k}` · {c['description'][lg]}\n")
        o.append(f"| {T['code']} | {T['name']} | X12 | EDIFACT | GS1 |\n|---|---|---|---|---|")
        for v in c['values']: o.append(f"| `{v['code']}` | {esc(v['name'][lg])} | {esc(v.get('x12',''))} | {esc(v.get('edifact',''))} | {esc(v.get('gs1',''))} |")
        o.append('')
    open(os.path.join(d, T['cl']), 'w', encoding='utf-8').write('\n'.join(o))
    # pitfalls
    o = [f"# {T['t_pit']}\n", f"_{T['gen']}_ [{T['back']}]({T['readme']})\n"]
    for p in s['pitfalls']: o.append(f"## {p['title'][lg]}\n\n_{p['area'][lg]}_\n\n{p['text'][lg]}\n")
    open(os.path.join(d, T['pit']), 'w', encoding='utf-8').write('\n'.join(o))
print('docs ok')

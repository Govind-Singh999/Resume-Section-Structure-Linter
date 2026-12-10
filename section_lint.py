"""Lint fictional resume section metadata; never process candidate identities."""
import unicodedata

ALIASES={'experience':'experience','work experience':'experience','employment':'experience','education':'education','skills':'skills','technical skills':'skills','summary':'summary','professional summary':'summary','certifications':'certifications','projects':'projects'}
REQUIRED={'experience','education','skills'}

def analyze(rows):
    if not isinstance(rows,list) or len(rows)>100: raise ValueError('invalid section list')
    counts={};empty=[];unknown=[]
    for index,row in enumerate(rows,1):
        if not isinstance(row,dict) or set(row)!={'heading','word_count'}: raise ValueError('invalid row')
        heading,n=row['heading'],row['word_count']
        if not isinstance(heading,str) or not 1<=len(heading)<=80 or any(unicodedata.category(c).startswith('C') for c in heading) or type(n) is not int or not 0<=n<=100000: raise ValueError('invalid heading or count')
        label=' '.join(unicodedata.normalize('NFKC',heading).casefold().split())
        if not label: raise ValueError('empty heading')
        if label not in ALIASES: unknown.append(index);continue
        key=ALIASES[label];counts[key]=counts.get(key,0)+1
        if n==0: empty.append(index)
    return {'missing_required_sections':sorted(REQUIRED-counts.keys()),'duplicate_sections':sorted(k for k,v in counts.items() if v>1),'empty_section_indices':empty,'unknown_heading_indices':unknown,'recognized_sections':len(counts)}


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError('duplicate JSON key')
        result[key] = value
    return result


def main():
    import argparse
    import json
    from pathlib import Path
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    args = parser.parse_args()
    try:
        if not args.input.is_file():
            raise ValueError('regular input file required')
        with args.input.open('rb') as handle:
            data = handle.read(2_000_001)
        if len(data) > 2_000_000:
            raise ValueError('input too large')
        result = analyze(json.loads(data, object_pairs_hook=_unique_object))
        print(json.dumps(result, indent=2, allow_nan=False))
    except (OSError, ValueError, TypeError, OverflowError, RecursionError) as exc:
        parser.exit(2, f'Invalid input: {type(exc).__name__}\n')


if __name__ == '__main__':
    main()

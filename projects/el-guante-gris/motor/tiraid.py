import json,sys
T=json.load(open(f'timeline{sys.argv[1]}.json'));fr=[float(x) for x in sys.argv[2].split(',')]
a,b=(int(x) for x in sys.argv[3].split(':')) if len(sys.argv)>3 else (0,99)
print(' '.join(f"{o['id']}:"+','.join(str(round(o['dur']*f,2)) for f in fr) for o in T[a:b]))

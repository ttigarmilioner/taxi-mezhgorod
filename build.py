import json,math,datetime
P='hero/'
NB='\u00a0'
LOGIC=r'''
const CITIES={
msk:{n:'Москва',v:'Москву',g:'Москвы',km:425,s:'L2',via:['Владимир',240]},
vla:{n:'Владимир',v:'Владимир',g:'Владимира',km:240,s:'L2'},
yar:{n:'Ярославль',v:'Ярославль',g:'Ярославля',km:350,s:'L1',via:['Иваново',240]},
iva:{n:'Иваново',v:'Иваново',g:'Иванова',km:240,s:'L1'},
kir:{n:'Киров',v:'Киров',g:'Кирова',km:570,s:'U',via:['Шахунья',240]},
yos:{n:'Йошкар-Ола',v:'Йошкар-Олу',g:'Йошкар-Олы',km:330,s:'U',via:['Чебоксары',240]},
kaz:{n:'Казань',v:'Казань',g:'Казани',km:395,s:'R1',via:['Чебоксары',240]},
che:{n:'Чебоксары',v:'Чебоксары',g:'Чебоксар',km:240,s:'R1'},
sar:{n:'Саранск',v:'Саранск',g:'Саранска',km:290,s:'R2',via:['Арзамас',112]},
arz:{n:'Арзамас',v:'Арзамас',g:'Арзамаса',km:112,s:'R2'},
svr:{n:'Саров',v:'Саров',g:'Сарова',km:190,s:'R2',via:['Арзамас',112]}
};
const RATE={eco:35,com:42,van:60};
const rub=(n)=>n.toLocaleString('ru-RU').replace(/\s/g,'\u00a0')+'\u00a0₽';
const cost=(km,c)=>Math.round(km*RATE[c]/100)*100;
const iso=(add)=>{const d=new Date();d.setDate(d.getDate()+add);return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');};
class Component extends DCLogic {
  constructor(p){super(p);this.state={to:'msk',rev:false,date:iso(1),time:'09:00',cls:'eco',day:'завтра',part:'утром',who:'2',phone:'',agree:false,err:'',done:false};}
  base(){
    const s=this.state,c=CITIES[s.to],set=(k)=>(e)=>this.setState({[k]:e.target.value,done:false,err:''});
    const cls=this.phrase?(+s.who>4?'van':'eco'):s.cls;
    const min=c?Math.round(c.km/75*60/10)*10:0;
    const v={to:s.to,date:s.date,today:iso(0),time:s.time,cls:s.cls,phone:s.phone,agree:s.agree,err:s.err,hasErr:!!s.err,done:s.done,form:!s.done,
      price:c?rub(cost(c.km,cls)):'По запросу',
      trip:c?c.km+' км, около '+Math.floor(min/60)+' ч'+(min%60?' '+min%60+' мин':''):'Стоимость рассчитает диспетчер',
      homeLabel:s.rev?'Куда':'Откуда',cityLabel:s.rev?'Откуда':'Куда',dir:s.rev?'column-reverse':'column',rowdir:s.rev?'row-reverse':'row',
      setTo:set('to'),setDate:set('date'),setTime:set('time'),setCls:set('cls'),setPhone:set('phone'),
      setAgree:(e)=>this.setState({agree:e.target.checked,err:''}),
      swap:()=>this.setState({rev:!s.rev,done:false}),
      again:()=>this.setState({done:false}),
      send:(e)=>{e.preventDefault();
        if(s.phone.replace(/\D/g,'').length<10)return this.setState({err:'Укажите номер целиком, например +7 900 123-45-67'});
        if(!s.agree)return this.setState({err:'Отметьте согласие, без него мы не можем принять номер'});
        this.setState({done:true,err:''});}};
    for(const k in CITIES){v[k]={pick:()=>this.setState({to:k,done:false}),on:s.to===k,cls:s.to===k?'city on':'city',p:rub(cost(CITIES[k].km,cls)),km:CITIES[k].km+' км'};}
    return v;
  }
'''
OPTS=''.join(f'<option value="{k}">{n}</option>' for k,n in [('msk','Москва'),('vla','Владимир'),('yar','Ярославль'),('iva','Иваново'),('kir','Киров'),('yos','Йошкар-Ола'),('kaz','Казань'),('che','Чебоксары'),('sar','Саранск'),('arz','Арзамас'),('svr','Саров'),('other','Другой город')])
CLS='<option value="eco">Эконом</option><option value="com">Комфорт</option><option value="van">Минивэн</option>'
SWAP='<svg width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 3v13M2.5 12.5 6 16l3.500-3.500M14 17V4M10.500 7.500 14 4l3.500 3.500"></path></svg>'
PIN='<svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M8 14.500s5-4.300 5-8.200A5 5 0 0 0 3 6.300c0 3.900 5 8.200 5 8.200z"></path><circle cx="8" cy="6.300" r="1.600"></circle></svg>'
NAV='<header class="top"><a class="logo" href="#top">Выезд</a><button class="town" type="button">'+PIN+'Нижний Новгород</button><nav class="nav" aria-label="Разделы"><a href="#top">Направления</a><a href="#top">Тарифы</a><a href="#top">Аэропорт и вокзалы</a><a href="#top">Компаниям</a></nav><a class="tel" href="tel:+78310000000">+7 (831) 000-00-00</a></header>'
def page(name,title,fonts,css,body,logic,h):
    pv=json.dumps({"$preview":{"width":1440,"height":h}})
    s=f'''<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{fonts}&display=swap">
<style>
body{{margin:0}}
*,*::before,*::after{{box-sizing:border-box}}
button,input,select{{font:inherit;color:inherit;letter-spacing:inherit}}button,select{{cursor:pointer}}
a{{color:inherit}}a:hover{{color:inherit;opacity:.75}}
.top{{display:flex;align-items:center;gap:28px;min-height:76px}}.logo{{font-size:28px;font-weight:800;text-decoration:none;letter-spacing:-.02em}}
.town{{display:inline-flex;align-items:center;gap:6px;min-height:44px;border:0;background:none;padding:0;font-size:16px}}
.nav{{display:flex;gap:26px;margin-left:auto}}.nav a{{text-decoration:none;font-size:16px;line-height:44px}}.tel{{font-weight:700;font-size:18px;text-decoration:none;white-space:nowrap;line-height:44px}}
@media(max-width:1080px){{.nav{{display:none}}.tel{{margin-left:auto}}}}
@media(max-width:560px){{.top{{flex-wrap:wrap;gap:0 14px;padding-block:8px;min-height:0}}.town{{order:3;width:100%;min-height:36px;font-size:15px}}.tel{{font-size:16px}}.logo{{font-size:25px}}}}
{css}
@media(prefers-reduced-motion:reduce){{*{{transition:none!important;animation:none!important}}}}
</style>
</helmet>
{body}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{pv}'>{LOGIC}{logic}
}}
</script>
</body>
</html>
'''
    open(P+name+'.html','w',encoding='utf-8').write(s)

DONE='<sc-if value="{{done}}" hint-placeholder-val="{{false}}"><div class="done" role="status"><b>Заявка принята</b><span>Диспетчер перезвонит, подтвердит цену и время подачи.</span><button type="button" onClick="{{again}}">Изменить поездку</button></div></sc-if>'
ERR='<sc-if value="{{hasErr}}" hint-placeholder-val="{{false}}"><p class="err" role="alert">{{err}}</p></sc-if>'
AG='<label class="agree"><input type="checkbox" checked="{{agree}}" onChange="{{setAgree}}"><span>Согласен на <a href="#top">обработку персональных данных</a></span></label>'

# ---------- A
def city(k,n,extra=''): return f'<button type="button" class="{{{{{k}.cls}}}}" aria-pressed="{{{{{k}.on}}}}" onClick="{{{{{k}.pick}}}}"><b>{n}</b><span><i>{{{{{k}.km}}}}, </i>{{{{{k}.p}}}}</span></button>'
paths={'U':('M90 360V12','M72 30 90 12l18 18'),
'L1':('M90 360V130Q90 90 50 90H14','M32 72 14 90l18 18'),'L2':('M90 360V300Q90 260 50 260H14','M32 242 14 260l18 18'),
'R1':('M90 360V130Q90 90 130 90H166','M148 72 166 90l-18 18'),'R2':('M90 360V300Q90 260 130 260H166','M148 242 166 260l-18 18')}
allp=''.join(a+b for a,b in paths.values())
css='''.a{font-family:"Golos Text",Arial,sans-serif;background:#0a55bd;color:#fff;padding:12px;min-height:100vh}
.plate{border:4px solid #fff;border-radius:30px;padding:4px 44px 36px;min-height:calc(100vh - 24px)}
.cols{max-width:1328px;margin:0 auto;display:grid;grid-template-columns:minmax(0,1fr) 420px;grid-template-areas:"h f" "s f";gap:18px 56px;align-items:start}
.cols h1{grid-area:h;margin:14px 0 0;font-size:clamp(32px,4.1vw,58px);line-height:1.04;font-weight:700;letter-spacing:-.025em;text-wrap:balance}
.sign{grid-area:s;display:grid;grid-template-columns:minmax(0,1fr) 180px minmax(0,1fr);max-width:800px}
.sign svg{grid-column:2;grid-row:2;width:100%;height:360px;display:block;fill:none;stroke-width:15;stroke-linecap:round;stroke-linejoin:round}
.sign path{vector-effect:non-scaling-stroke}
.up{grid-column:1/-1;grid-row:1;display:flex;justify-content:center;gap:8px;text-align:center}
.side{grid-row:2;display:grid;grid-template-rows:180px 180px}.side>div{display:flex;flex-direction:column;justify-content:center}.lft{grid-column:1;text-align:right}.lft>div{align-items:flex-end}.rgt{grid-column:3}.rgt>div{align-items:flex-start}
.city{border:0;background:none;border-radius:10px;padding:6px 14px;text-align:inherit;min-height:44px;transition:background .15s}.city:hover{background:#0946a0}.city b{display:block;font-size:28px;line-height:1.1;font-weight:700}.city>span{font-size:15px;white-space:nowrap}
.sign i{font-style:normal}.city.on{background:#fff;color:#0a3f91}
.here{grid-column:1/-1;justify-self:center;background:#fff;color:#111;border-radius:10px;padding:9px 24px;font-size:22px;font-weight:700}
.f{grid-area:f;background:#fff;color:#10151d;border-radius:18px;padding:26px;display:flex;flex-direction:column;gap:14px;margin-top:20px}
.f .fld{display:block;font-size:14px;color:#4a5563}.f .in{display:block;width:100%;height:50px;margin-top:4px;border:1.5px solid #8b97a6;border-radius:10px;background:#fff;color:#10151d;padding:0 14px;font-size:18px;font-weight:500;line-height:47px}
.a :focus-visible{outline:3px solid #ffc800;outline-offset:2px}.f :focus-visible{outline-color:#0a55bd}
.go{height:58px;border:0;border-radius:12px;background:#ffc800;color:#111;font-size:19px;font-weight:700;width:100%}.go:hover{background:#ffb700}
.agree{display:flex;gap:10px;align-items:center;font-size:14px;line-height:1.3;min-height:28px}.agree input{width:22px;height:22px;flex:none;margin:0;accent-color:#0a55bd}.err{margin:0;color:#b3180f;font-size:15px}
.done{display:flex;flex-direction:column;gap:8px;font-size:17px;line-height:1.4}.done b{font-size:24px}.done button{align-self:flex-start;min-height:44px;border:0;background:none;padding:0;text-decoration:underline;color:#0a55bd}
@media(max-width:1080px){.cols{grid-template-columns:minmax(0,1fr);grid-template-areas:"h" "f" "s"}.sign{max-width:none}.f{margin-top:0}}
@media(max-width:560px){.a{padding:6px}.plate{padding:2px 12px 22px;border-width:3px;border-radius:22px}.f{padding:18px 16px}.sign{grid-template-columns:minmax(0,1fr) 84px minmax(0,1fr);margin-top:10px}.city{padding:5px 6px}.city b{font-size:17px}.city>span{font-size:14px}.sign i{display:none}.sign svg{stroke-width:10}.here{font-size:18px}}'''
def grp(*x): return '<div>'+''.join(city(*i) for i in x)+'</div>'
body=f'''<div class="a" id="top"><div class="plate"><div style="max-width:1328px;margin:0 auto">{NAV}</div><main class="cols">
<h1>Такси из Нижнего Новгорода в{NB}другой город</h1>
<section class="sign" aria-label="Выбор направления">
<div class="up">{city('kir','Киров')}{city('yos','Йошкар-Ола')}</div>
<div class="side lft">{grp(('yar','Ярославль'),('iva','Иваново'))}{grp(('msk','Москва'),('vla','Владимир'))}</div>
<svg viewBox="0 0 180 360" preserveAspectRatio="none" aria-hidden="true"><path d="{allp}" stroke="#5f97e6"></path><path d="{{{{road}}}}" stroke="#ffffff"></path></svg>
<div class="side rgt">{grp(('kaz','Казань'),('che','Чебоксары'))}{grp(('sar','Саранск'),('svr','Саров'),('arz','Арзамас'))}</div>
<div class="here">Нижний Новгород</div>
</section>
<form class="f" onSubmit="{{{{send}}}}" noValidate="{{{{true}}}}">
<div style="display:flex;gap:10px;align-items:center"><div style="flex:1;min-width:0;display:flex;gap:10px;flex-direction:{{{{dir}}}}"><div class="fld">{{{{homeLabel}}}}<div class="in" style="background:#eef2f7;border-color:#eef2f7">Нижний Новгород</div></div><label class="fld">{{{{cityLabel}}}}<select class="in" value="{{{{to}}}}" onChange="{{{{setTo}}}}">{OPTS}</select></label></div>
<button type="button" onClick="{{{{swap}}}}" aria-label="Поменять города местами" style="width:46px;height:46px;flex:none;border:1.5px solid #8b97a6;border-radius:50%;background:#fff;color:#0a55bd;display:grid;place-items:center;padding:0;margin-top:20px">{SWAP}</button></div>
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px"><label class="fld">Дата<input class="in" type="date" min="{{{{today}}}}" value="{{{{date}}}}" onChange="{{{{setDate}}}}"></label><label class="fld">Время подачи<input class="in" type="time" value="{{{{time}}}}" onChange="{{{{setTime}}}}"></label></div>
<label class="fld">Машина<select class="in" value="{{{{cls}}}}" onChange="{{{{setCls}}}}">{CLS}</select></label>
<div aria-live="polite" style="padding:4px 0 2px"><div style="font-size:42px;line-height:1.05;font-weight:700;letter-spacing:-.025em">{{{{price}}}}</div><div style="font-size:15px;color:#4a5563;margin-top:4px">За всю машину. {{{{trip}}}}</div></div>
{DONE}<sc-if value="{{{{form}}}}" hint-placeholder-val="{{{{true}}}}"><div style="display:flex;flex-direction:column;gap:12px"><label class="fld">Телефон<input class="in" type="tel" autocomplete="tel" placeholder="+7" value="{{{{phone}}}}" onChange="{{{{setPhone}}}}"></label>{ERR}<button class="go" type="submit">Заказать поездку</button>{AG}</div></sc-if>
</form></main></div></div>'''
page('a-ukazatel','Вариант А. Дорожный указатель','family=Golos+Text:wght@400;500;700;800',css,body,'''  renderVals(){const v=this.base(),P='''+json.dumps({k:a+b for k,(a,b) in paths.items()})+''';const c=CITIES[this.state.to];v.road=c?P[c.s]:'M0 0';return v;}''',900)

# ---------- B
L0,T0,KX,KY=32.6,58.85,78.4,140
xy=lambda p:((p[0]-L0)*KX,(T0-p[1])*KY)
def smooth(pts):
    q=[xy(p) for p in pts];q=[q[0]]+q+[q[-1]];d=f'M{q[1][0]:.0f} {q[1][1]:.0f}'
    for i in range(1,len(q)-2):
        a,b,c,e=q[i-1:i+3]
        d+=f'C{b[0]+(c[0]-a[0])/6:.0f} {b[1]+(c[1]-a[1])/6:.0f} {c[0]-(e[0]-b[0])/6:.0f} {c[1]-(e[1]-b[1])/6:.0f} {c[0]:.0f} {c[1]:.0f}'
    return d
volga=[(33.46,56.85),(34.3,56.27),(35.0,56.5),(35.9,56.86),(37.1,56.75),(37.6,57.2),(38.45,57.75),(38.85,58.06),(39.9,57.63),(40.93,57.75),(42.15,57.45),(43.1,57.3),(43.2,56.85),(43.47,56.64),(44.0,56.34),(44.9,56.1),(46.0,56.12),(46.57,56.34),(47.25,56.17),(48.3,56.0),(49.05,55.78),(49.25,55.2),(48.7,54.7),(48.45,54.3),(48.6,53.6)]
oka=[(37.2,54.62),(37.5,54.88),(38.2,54.9),(38.8,55.08),(39.7,54.65),(40.6,54.72),(41.4,54.94),(41.75,55.3),(42.07,55.57),(43.05,55.96),(43.45,56.22),(44.0,56.34)]
kama=[(53,55.9),(51.8,55.65),(50.6,55.3),(49.3,55.25)]
vyatka=[(49.0,58.9),(49.7,58.6),(48.6,58.1),(49.9,57.3),(51.2,56.2),(51.5,55.6)]
NN=(44.0,56.33)
C=dict(msk=(37.62,55.75),vla=(40.41,56.13),yar=(39.87,57.6),iva=(40.97,57.0),kir=(49.66,58.55),yos=(47.89,56.63),kaz=(49.1,55.8),che=(47.25,56.13),sar=(45.18,54.18),arz=(43.84,55.39),svr=(43.32,54.93))
R=dict(msk=[NN,(42.2,56.22),C['vla'],(39,55.9),C['msk']],vla=[NN,(42.2,56.22),C['vla']],iva=[NN,(42.4,56.75),C['iva']],yar=[NN,(42.4,56.75),C['iva'],(40.3,57.3),C['yar']],kir=[NN,(45.2,57.05),(46.6,57.67),(48.2,58.3),C['kir']],yos=[NN,(45.5,55.98),C['che'],C['yos']],kaz=[NN,(45.5,55.98),C['che'],(48.2,55.82),C['kaz']],che=[NN,(45.5,55.98),C['che']],arz=[NN,(43.95,55.85),C['arz']],sar=[NN,(43.95,55.85),C['arz'],(44.6,54.8),C['sar']],svr=[NN,(43.95,55.85),C['arz'],C['svr']])
roads={}
for k,v in R.items():
    c=next((p for q in('vla','iva','che','arz') if q!=k for p in[C[q]] if p in v),None)
    m=v.index(c) if c else 0
    roads[k]=(smooth(v[:m+1]) if m else '')+smooth(v[m:])
W,H=1440,690
css='''.b{font-family:"Onest",Arial,sans-serif;color:#10291c;background:#d5e5c6}
.b .top{padding-inline:56px;background:#fff}
.stage{position:relative;height:690px;overflow:hidden}
.map{position:absolute;right:0;top:0;width:1440px;aspect-ratio:1440/690}.map>svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible;fill:none;stroke-linecap:round;stroke-linejoin:round}
.head{position:absolute;left:56px;top:44px;width:470px;z-index:2}.head h1{margin:0;font-size:46px;line-height:1.05;font-weight:800;letter-spacing:-.035em}.head p{margin:16px 0 0;font-size:18px;line-height:1.45;max-width:290px}
.cost{position:absolute;left:56px;bottom:36px;z-index:2}.cost b{display:block;font-size:68px;line-height:1;font-weight:800;letter-spacing:-.045em;color:#c8102e}.cost>span{font-size:18px;display:block;margin-top:8px}
.city{position:absolute;border:0;background:none;padding:0;width:44px;height:44px;margin:-22px 0 0 -22px}.city::before{content:"";position:absolute;inset:14px;border-radius:50%;background:#fff;border:4px solid #10291c;transition:inset .15s}.city:hover::before{inset:11px}
.city>span{position:absolute;left:36px;top:50%;transform:translateY(-50%);text-align:left;white-space:nowrap;font-size:15px;line-height:1.2}.city>span b{display:block;font-size:18px;font-weight:700}
.city.on{z-index:2}.city.on::before{inset:9px;background:#c8102e;border-color:#fff}.city.on>span{background:#c8102e;color:#fff;border-radius:8px;padding:6px 11px;left:40px}
.l span,.city.l.on>span{left:auto;right:36px;text-align:right}.l .city>span,.l .city.on>span{left:auto;right:38px;text-align:right}.d .city>span,.d .city.on>span{left:50%;top:38px;transform:translateX(-50%);text-align:center}
.u .city>span,.u .city.on>span{left:50%;top:auto;bottom:38px;transform:translateX(-50%);text-align:center}
.nn{position:absolute;transform:translate(-50%,-50%);width:26px;height:26px;border-radius:8px;background:#10291c;border:4px solid #fff}.nn span{position:absolute;left:50%;bottom:26px;transform:translateX(-50%);font-size:22px;font-weight:800;white-space:nowrap;letter-spacing:-.02em}
.bar{background:#10291c;color:#fff;padding:22px 56px 18px}.bar form{display:flex;flex-wrap:wrap;gap:10px;align-items:flex-end}.fld{display:block;font-size:14px;flex:1 1 130px;color:#d5e5c6}.in{display:block;width:100%;height:54px;margin-top:5px;border:0;border-radius:8px;background:#fff;color:#10291c;padding:0 12px;font-size:17px;font-weight:600;line-height:54px;white-space:nowrap}
.b :focus-visible{outline:3px solid #c8102e;outline-offset:2px}.bar :focus-visible{outline-color:#8fc6ff}
.route{display:flex;gap:6px;align-items:flex-end;flex:3 1 390px}.sw{width:46px;height:54px;flex:none;border:0;border-radius:8px;background:#2a4a39;color:#fff;display:grid;place-items:center;padding:0}
.go{height:54px;border:0;border-radius:8px;background:#e0213f;color:#fff;font-size:17px;font-weight:700;padding:0 18px;flex:1 0 auto;white-space:nowrap}.go:hover{background:#c8102e}
.agree{display:inline-flex;gap:10px;align-items:center;font-size:14px;min-height:30px}.agree input{width:20px;height:20px;margin:0;accent-color:#e0213f}.err{margin:0;font-size:15px;color:#ffb9c2}.foot{flex:1 0 100%;display:flex;flex-wrap:wrap;gap:4px 24px;align-items:center}
.done{display:flex;flex-wrap:wrap;gap:6px 20px;align-items:center;font-size:17px;min-height:109px}.done b{font-size:24px}.done button{min-height:44px;border:0;background:none;text-decoration:underline;padding:0}
@media(max-width:1240px){.stage{height:auto;display:flex;flex-direction:column;padding:28px 0 0}.head,.cost{position:static;width:auto;padding:0 32px}.head p{max-width:none}.map{position:relative;right:auto;width:128%;margin-left:-27%;flex:none;margin-top:14px}.cost{padding-block:14px 22px}.b .top,.bar{padding-inline:32px}}
@media(max-width:560px){.head,.cost{padding-inline:16px}.head h1{font-size:34px}.head p{font-size:16px;margin-top:10px}.cost b{font-size:52px}.cost>span{font-size:16px}.b .top,.bar{padding-inline:16px}.bar .fld{flex-basis:46%}.bar .route{flex-basis:100%}.bar .route .fld{flex:1 1 0}.city>span b{font-size:13px;font-weight:600}.city i{display:none}.city::before{inset:17px;border-width:2.5px}.city.on::before{inset:14px}.city>span,.city.on>span{left:32px}.city.on>span{padding:3px 7px}.l .city>span,.l .city.on>span{right:32px}.d .city>span,.d .city.on>span{top:32px}.u .city>span,.u .city.on>span{bottom:31px;top:auto;left:50%}.d .city>span,.d .city.on>span{left:50%}.nn{width:16px;height:16px;border-width:3px;border-radius:5px}.nn span{font-size:14px;bottom:15px}.in{padding:0 9px;font-size:16px}.go{flex-basis:100%}.map text{display:none}}
.city i{font-style:normal}'''
names=dict(msk='Москва',vla='Владимир',yar='Ярославль',iva='Иваново',kir='Киров',yos='Йошкар-Ола',kaz='Казань',che='Чебоксары',sar='Саранск',arz='Арзамас',svr='Саров')
side=dict(kir='l',svr='l',kaz='d',che='d',vla='d',msk='d',yos='u')
def mc(k):
    x,y=xy(C[k])
    return f'<div class="{side.get(k,"r")}"><button type="button" class="{{{{{k}.cls}}}}" aria-pressed="{{{{{k}.on}}}}" onClick="{{{{{k}.pick}}}}" style="left:{x/W*100:.2f}%;top:{y/H*100:.2f}%"><span><b>{names[k]}</b><i>{{{{{k}.p}}}}</i></span></button></div>'
nx,ny=xy(NN)
svg=f'''<svg viewBox="0 0 {W} {H}" aria-hidden="true"><g stroke="#3d94d1"><path d="{smooth(volga)}" stroke-width="9"></path><path d="{smooth(volga[10:13])}" stroke-width="20"></path><path d="{smooth(volga[16:19])}" stroke-width="16"></path><path d="{smooth(volga[20:])}" stroke-width="26"></path><path d="{smooth(oka)}" stroke-width="7"></path><path d="{smooth(kama)}" stroke-width="16"></path><path d="{smooth(vyatka)}" stroke-width="5"></path></g>
<g stroke="#ffffff" stroke-width="6">{''.join(f'<path d="{d}"></path>' for k,d in roads.items() if k not in('vla','iva','che','arz'))}</g><path d="{{{{road}}}}" stroke="#c8102e" stroke-width="10"></path>
<g fill="#1a5f94" stroke="none" font-size="17" font-style="italic"><text x="745" y="182">Волга</text><text x="640" y="560">Ока</text></g></svg>'''
body=f'''<div class="b" id="top">{NAV}<main><div class="stage">
<div class="head"><h1>Междугороднее такси из Нижнего Новгорода</h1><p>Выберите город на карте. Цена указана за{NB}всю машину.</p></div>
<div class="map">{svg}{''.join(mc(k) for k in C)}<div class="nn" style="left:{nx/W*100:.2f}%;top:{ny/H*100:.2f}%"><span>Нижний Новгород</span></div></div>
<div class="cost" aria-live="polite"><b>{{{{price}}}}</b><span>{{{{trip}}}}</span></div></div>
<div class="bar">{DONE}<sc-if value="{{{{form}}}}" hint-placeholder-val="{{{{true}}}}"><form onSubmit="{{{{send}}}}" noValidate="{{{{true}}}}">
<div class="route" style="flex-direction:{{{{rowdir}}}}"><div class="fld">{{{{homeLabel}}}}<div class="in" style="background:#d5e5c6;overflow:hidden;text-overflow:ellipsis">Нижний Новгород</div></div><button class="sw" type="button" onClick="{{{{swap}}}}" aria-label="Поменять города местами"><span style="display:grid;transform:rotate(90deg)">{SWAP}</span></button><label class="fld">{{{{cityLabel}}}}<select class="in" value="{{{{to}}}}" onChange="{{{{setTo}}}}">{OPTS}</select></label></div>
<label class="fld">Дата<input class="in" type="date" min="{{{{today}}}}" value="{{{{date}}}}" onChange="{{{{setDate}}}}"></label><label class="fld">Время подачи<input class="in" type="time" value="{{{{time}}}}" onChange="{{{{setTime}}}}"></label><label class="fld">Машина<select class="in" value="{{{{cls}}}}" onChange="{{{{setCls}}}}">{CLS}</select></label><label class="fld">Телефон<input class="in" type="tel" autocomplete="tel" placeholder="+7" value="{{{{phone}}}}" onChange="{{{{setPhone}}}}"></label><button class="go" type="submit">Заказать поездку</button>
<div class="foot">{AG}{ERR}</div></form></sc-if></div></main></div>'''
page('b-karta','Вариант Б. Карта направлений','family=Onest:wght@400;600;700;800',css,body,'''  renderVals(){const v=this.base(),R='''+json.dumps(roads)+''';v.road=R[this.state.to]||'M0 0';return v;}''',910)

# ---------- C
css='''.c{font-family:"Sofia Sans",Arial,sans-serif;background:#ffcb05;color:#111;min-height:100vh;display:flex;flex-direction:column}
.wrap{width:100%;max-width:1328px;margin:0 auto}.pad{padding:0 56px}
.c h1{margin:14px 0 10px;font-size:24px;line-height:1.2;font-weight:700}
.say{display:grid;grid-template-columns:minmax(0,1fr) 390px;gap:0 40px;align-items:start;padding-bottom:36px}
.ln{font-family:"Sofia Sans Extra Condensed","Arial Narrow",sans-serif;font-weight:800;font-size:clamp(50px,8.2vw,118px);line-height:1.02;letter-spacing:-.022em}.l1{grid-column:1/-1}
.pick{position:relative;display:inline-block;border-bottom:.055em solid #111;line-height:.92;transition:background .15s}.pick:hover{background:#ffe27a}.pick:focus-within{background:#fff}
.pick select{position:absolute;inset:0;width:100%;height:100%;opacity:0;font-size:18px;font-family:Arial,sans-serif;letter-spacing:0}
.pick svg{width:.24em;height:.24em;margin-left:.1em;vertical-align:.13em}
.ord{background:#fff;border-radius:6px;padding:24px;display:flex;flex-direction:column;gap:12px;margin-top:14px}
.ord .in{display:block;width:100%;height:54px;border:2px solid #111;border-radius:6px;background:#fff;padding:0 14px;font-size:19px;margin-top:4px}
.go{height:60px;width:100%;border:0;border-radius:6px;background:#111;color:#fff;font-size:20px;font-weight:700}.go:hover{background:#333}.c :focus-visible{outline:3px solid #0a55bd;outline-offset:2px}
.agree{display:flex;gap:10px;align-items:center;font-size:15px;min-height:28px}.agree input{width:22px;height:22px;flex:none;margin:0;accent-color:#111}.err{margin:0;color:#b3180f;font-size:16px}
.done{display:flex;flex-direction:column;gap:8px;font-size:18px}.done b{font-size:25px}.done button{align-self:flex-start;min-height:44px;border:0;background:none;padding:0;text-decoration:underline}
.turn{min-height:44px;border:0;background:none;padding:0;font-size:18px;font-weight:600;display:inline-flex;align-items:center;gap:8px;margin-top:22px;text-decoration:underline;text-underline-offset:4px}
.road{background:#1d1d1f;color:#fff;margin-top:auto;padding-block:20px 0}.track{position:relative;height:150px}
.stop{position:absolute;top:0;transform:translateX(-50%);text-align:center;font-size:17px;line-height:1.25;white-space:nowrap;transition:left .7s}.stop b{display:block;font-weight:700}.stop i{position:absolute;left:50%;top:48px;width:3px;height:16px;margin-left:-1.5px;background:#fff}.stop.s0{left:0;transform:none;text-align:left}.stop.s0 i{left:1px}.stop.s2{left:auto;right:0;transform:none;text-align:right}.stop.s2 i{left:auto;right:0}
.dash{position:absolute;left:-60px;right:-60px;top:104px;height:5px;background:repeating-linear-gradient(90deg,#fff 0 46px,transparent 46px 84px)}
.car{position:absolute;top:72px;width:148px;margin-left:-74px;transition:left .9s cubic-bezier(.3,.7,.2,1)}
@media(max-width:1080px){.pad{padding:0 32px}.say{grid-template-columns:minmax(0,1fr)}.ln{font-size:clamp(46px,11.6vw,124px)}.ord{margin-top:22px}}
@media(max-width:560px){.pad{padding:0 16px}.c h1{font-size:19px;margin-top:6px}.ln{font-size:15.4vw}.ord{padding:18px}.turn{margin-top:14px}.stop{font-size:14px}.car{width:104px;margin-left:-52px;top:81px}.road{overflow:hidden}}'''
CH='<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="4" aria-hidden="true"><path d="M2 6l8 8 8-8"></path></svg>'
def pk(val,lab,cur,fn,opts): return f'<span class="pick"><span aria-hidden="true">{{{{{val}}}}}{CH}</span><select aria-label="{lab}" value="{{{{{cur}}}}}" onChange="{{{{{fn}}}}}">{opts}</select></span>'
o=lambda *a:''.join(f'<option value="{x}">{x}</option>' for x in a)
WHO=''.join(f'<option value="{i}">{n}</option>' for i,n in enumerate(['без попутчиков','вдвоём','втроём','вчетвером','впятером','вшестером'],1))
CAR='''<svg class="car" style="left:{{carX}}" viewBox="0 0 148 70" aria-hidden="true"><rect x="22" y="1" width="22" height="68" rx="4" fill="#000"></rect><rect x="104" y="1" width="22" height="68" rx="4" fill="#000"></rect><path d="M14 6Q40 3 74 4T132 9Q146 14 146 35T132 61Q108 66 74 66T14 64Q3 60 3 35T14 6z" fill="#ffcb05"></path><path d="M94 11Q110 18 110 35T94 59L82 54V16z" fill="#22303a"></path><path d="M26 14Q20 22 20 35T26 56L38 52V18z" fill="#22303a"></path><path d="M40 10H80L76 14H44zM40 60H80L76 56H44z" fill="#22303a"></path><rect x="52" y="24" width="16" height="22" rx="3" fill="#fff"></rect><path d="M52 24h8v5.500h-8zM60 29.500h8V35h-8zM52 35h8v5.500h-8zM60 40.500h8V46h-8z" fill="#111"></path><path d="M137 13l6 7v6l-6-5zM137 57l6-7v-6l-6 5z" fill="#fff"></path></svg>'''
body=f'''<div class="c" id="top"><div class="pad"><div class="wrap">{NAV}<main><h1>Такси межгород из Нижнего Новгорода</h1><form class="say" onSubmit="{{{{send}}}}" noValidate="{{{{true}}}}">
<div class="ln l1">{{{{line1}}}}</div><div><div class="ln">{{{{prep}}}} {pk('cityWord','Город','to','setTo',OPTS)}</div><div class="ln">{pk('day','День','day','setDay',o('сегодня','завтра','послезавтра'))} {pk('part','Время суток','part','setPart',o('утром','днём','вечером','ночью'))}</div><div class="ln">{pk('whoWord','Сколько пассажиров','who','setWho',WHO)}</div>
<button class="turn" type="button" onClick="{{{{swap}}}}">{{{{turn}}}}</button></div>
<div class="ord"><div aria-live="polite"><div style="font-size:54px;line-height:1;font-weight:800;letter-spacing:-.03em">{{{{price}}}}</div><div style="font-size:17px;margin-top:6px">{{{{trip}}}}</div></div>
{DONE}<sc-if value="{{{{form}}}}" hint-placeholder-val="{{{{true}}}}"><div style="display:flex;flex-direction:column;gap:12px"><label style="font-size:16px">Телефон<input class="in" type="tel" autocomplete="tel" placeholder="+7" value="{{{{phone}}}}" onChange="{{{{setPhone}}}}"></label>{ERR}<button class="go" type="submit">Заказать поездку</button>{AG}</div></sc-if></div>
</form></main></div></div>
<div class="road pad"><div class="wrap track"><div class="dash"></div><div class="stop s0"><b>{{{{start}}}}</b>0 км<i></i></div><sc-if value="{{{{hasVia}}}}" hint-placeholder-val="{{{{true}}}}"><div class="stop" style="left:{{{{viaX}}}}"><b>{{{{viaN}}}}</b>{{{{viaKm}}}}<i></i></div></sc-if><div class="stop s2"><b>{{{{end}}}}</b>{{{{endKm}}}}<i></i></div>{CAR}</div></div></div>'''
page('c-fraza','Вариант В. Заказ одной фразой','family=Sofia+Sans:wght@400;600;700;800&family=Sofia+Sans+Extra+Condensed:wght@800',css,body,r'''  get phrase(){return true;}
  renderVals(){const s=this.state,v=this.base(),c=CITIES[s.to],n=c?c.n:'Другой город',set=(k)=>(e)=>this.setState({[k]:e.target.value,done:false});
    v.line1=s.rev?'Еду в Нижний Новгород':'Еду из Нижнего Новгорода';v.prep=s.rev?'из':'в';
    v.cityWord=c?(s.rev?c.g:c.v):(s.rev?'другого города':'другой город');
    v.day=s.day;v.part=s.part;v.who=s.who;v.whoWord=['','без попутчиков','вдвоём','втроём','вчетвером','впятером','вшестером'][+s.who];
    v.setDay=set('day');v.setPart=set('part');v.setWho=set('who');v.turn=s.rev?'Еду из Нижнего Новгорода':'Нужно обратно, в Нижний Новгород';
    v.start=s.rev?n:'Нижний Новгород';v.end=s.rev?'Нижний Новгород':n;v.endKm=c?c.km+' км':'';
    const a=c&&c.via,k=a?(s.rev?c.km-a[1]:a[1]):0;v.hasVia=!!a;v.viaN=a?a[0]:'';v.viaKm=k+' км';v.viaX=a?k/c.km*100+'%':'50%';
    v.carX=a?Math.max(24,k/c.km*50)+'%':'50%';
    if(+s.who>4&&c)v.trip=v.trip+', минивэн';
    return v;}''',900)

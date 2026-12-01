# Filmoda: YouTube'daki resmi film kanallarinin ucretsiz tam filmlerini TMDB ile eslestirir.
# Her gece calisir; YouTube API kurali geregi veri her gun yenilenir (30 gunden eski veri tutulmaz).
import os,json,re,time,urllib.request,urllib.parse,unicodedata
YT=os.environ["YT"];TM="91a5fe677d52ce465948f464c3cfd53b"
# Yalnizca filmlerin hak sahibi oldugu acik olan resmi yapim sirketi kanallari: (kanal, ad, iyelik)
KANAL=[("UCUALYmnkEmx8vlxIbpr2gmw","Arzu Film","Arzu Film'in"),("UCUX_iQoFXw2nYzIuuYdeWhg","Erler Film","Erler Film'in"),
       ("UCoe0QD045tgbTE6bsbRGU5w","BKM","BKM'nin"),("UCQkPrgNhhdOJR3OzTdWd5lQ","TRT Arşiv","TRT Arşiv'in"),("UCE7DCT5ikgv55I_cxXN1gmA","Ay Yapım","Ay Yapım'ın")]
def get(u,dene=3):
    for i in range(dene):
        try:return json.load(urllib.request.urlopen(u,timeout=30))
        except Exception as e:
            if i==dene-1:raise
            time.sleep(2)
def yt(path,**p):
    p["key"]=YT;return get("https://www.googleapis.com/youtube/v3/"+path+"?"+urllib.parse.urlencode(p))
def tm(path,**p):
    p["api_key"]=TM;return get("https://api.themoviedb.org/3"+path+"?"+urllib.parse.urlencode(p))
def sure(iso):
    m=re.match(r"PT(?:(\d+)H)?(?:(\d+)M)?",iso or "");return int(m.group(1) or 0)*60+int(m.group(2) or 0) if m else 0
def norm(s):
    s=s.replace("İ","i").replace("I","ı").lower()
    s=unicodedata.normalize("NFKD",s);s="".join(c for c in s if not unicodedata.combining(c))
    s=s.replace("ı","i")
    return re.sub(r"[^a-z0-9]+"," ",s).strip()
GURULTU=r"(full ?hd|4k( ultra hd)?|ultra hd|hd|tek par[cç]a|restorasyonlu|t[uü]rk filmi|ye[sş]il[cç]am filmi|eski t[uü]rk filmi|komedi filmi|full film( izle)?|filmi|izle|full)"
def temizle(t):
    t=t.replace("&#39;","'").replace("&amp;","&").replace("&quot;",'"')
    ana=t.split("|")[0]
    yil=None;m=re.search(r"\((19\d\d|20\d\d)\)",t)
    if m:yil=int(m.group(1))
    ana=re.sub(r"\(.*?\)","",ana)
    ana=re.sub(GURULTU,"",ana,flags=re.I)
    ana=re.sub(r"\s*[-–]\s*$","",ana).strip(" -–:")
    return ana.strip(),yil
KOT=r"(fragman|kamera arkas|sahne|klip|b[oö]l[uü]m|r[oö]portaj|belgesel|canl[iı]|live|derleme|en komik|kolaj)"
filmler={};say={"video":0,"uzun":0,"eslesen":0}
on=json.load(open("tools/yt-eslesme.json")) if os.path.exists("tools/yt-eslesme.json") else {}
for ki,(cid,ad,_iy) in enumerate(KANAL):
    ids=[];tok=None
    while True:
        p=dict(part="contentDetails",playlistId="UU"+cid[2:],maxResults=50)
        if tok:p["pageToken"]=tok
        r=yt("playlistItems",**p)
        ids+=[x["contentDetails"]["videoId"] for x in r.get("items",[])]
        tok=r.get("nextPageToken")
        if not tok:break
    say["video"]+=len(ids)
    for i in range(0,len(ids),50):
        r=yt("videos",part="snippet,contentDetails,status,statistics",id=",".join(ids[i:i+50]))
        for v in r.get("items",[]):
            dk=sure(v["contentDetails"].get("duration"));st=v.get("status",{})
            if dk<60 or st.get("privacyStatus")!="public":continue
            rr=v["contentDetails"].get("regionRestriction",{})
            if "TR" in rr.get("blocked",[]) or ("allowed" in rr and "TR" not in rr["allowed"]):continue
            bas=v["snippet"]["title"]
            if re.search(KOT,bas,re.I):continue
            say["uzun"]+=1
            ad2,yil=temizle(bas)
            if len(ad2)<2:continue
            anahtar=norm(ad2)+"|"+str(yil or "")
            if anahtar in on:mid=on[anahtar]
            else:
                mid=0
                try:
                    q=dict(query=ad2,language="tr-TR",include_adult="false")
                    if yil:q["year"]=yil
                    res=tm("/search/movie",**q).get("results",[])
                    aday=[x for x in res if x.get("original_language")=="tr" and (norm(x.get("title",""))==norm(ad2) or norm(x.get("original_title",""))==norm(ad2))]
                    if aday:
                        aday.sort(key=lambda x:-(x.get("vote_count") or 0));mid=aday[0]["id"]
                        on["_"+str(mid)]=aday[0]
                except Exception:pass
                on[anahtar]=mid;time.sleep(.03)
            if not mid:continue
            b=on.get("_"+str(mid))
            if not b or not b.get("poster_path"):continue
            izl=int(v.get("statistics",{}).get("viewCount",0) or 0)
            es=filmler.get(mid)
            if es and es["izl"]>=izl:continue
            filmler[mid]={"izl":izl,"v":v["id"],"k":ki,"dk":dk,"b":b}
say["eslesen"]=len(filmler)
json.dump(on,open("tools/yt-eslesme.json","w"),ensure_ascii=False,separators=(",",":"))
out=[]
for mid,x in sorted(filmler.items(),key=lambda kv:-kv[1]["izl"]):
    b=x["b"]
    out.append([mid,x["v"],x["k"],b.get("title"),b.get("poster_path"),b.get("genre_ids",[]),round(b.get("vote_average") or 0,1),b.get("vote_count") or 0,b.get("release_date") or "",round(b.get("popularity") or 0,1),x["dk"],1 if b.get("overview") else 0])
json.dump({"g":time.strftime("%Y-%m-%d"),"k":[k[1] for k in KANAL],"ki":[k[2] for k in KANAL],"f":out},open("yt.json","w"),ensure_ascii=False,separators=(",",":"))
print(say)

import os,glob,shutil,re
res='android/app/src/main/res'
# ikon peluncur: pakai PNG buatan sendiri, buang ikon adaptif bawaan Capacitor
for f in glob.glob(res+'/mipmap-anydpi*/*'):os.remove(f)
for d in glob.glob('icons/res/*'):
    dst=os.path.join(res,os.path.basename(d));os.makedirs(dst,exist_ok=True)
    for f in glob.glob(d+'/*.png'):shutil.copy(f,dst)
# splash bawaan Capacitor diganti
n=0
for f in glob.glob(res+'/drawable*/splash.png'):
    shutil.copy('icons/splash/port.png' if 'port' in f else 'icons/splash/land.png',f);n+=1
os.makedirs(res+'/drawable',exist_ok=True)
shutil.copy('icons/splash/land.png',res+'/drawable/splash.png')
# tema peluncuran (Android 12+): latar ungu
sp=res+'/values/styles.xml'
s=open(sp).read()
add='<item name="android:windowSplashScreenBackground">#3a2a5a</item>\n        <item name="android:windowSplashScreenAnimatedIcon">@mipmap/ic_launcher_foreground</item>'
if 'windowSplashScreenBackground' not in s:
    s=re.sub(r'(<style name="AppTheme.NoActionBarLaunch"[^>]*>)',r'\1\n        '+add,s,1)
open(sp,'w').write(s)
print('ikon+splash terpasang, splash:',n)

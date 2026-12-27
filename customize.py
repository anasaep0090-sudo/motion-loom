# Motion Loom changes, applied to AbsentMotion before the build.
import glob, os, re, subprocess

def read(p): return open(p, encoding='utf-8').read()
def write(p, t): open(p, 'w', encoding='utf-8').write(t)
def swap(p, old, new):
    t = read(p)
    assert old in t, 'not found in %s: %s' % (p, old)
    write(p, t.replace(old, new, 1))

# Name
for line in read('android/build.gradle.kts').split('\n'):
    if 'manifestPlaceholders["appLabel"]' in line:
        swap('android/build.gradle.kts', line, line.replace('AbsentMotion', 'Motion Loom'))
for p in glob.glob('shared/res/values*/strings.xml'):
    write(p, '\n'.join(l if 'update_external' in l else re.sub(r'(?<![/\w])AbsentMotion', 'Motion Loom', l)
                       for l in read(p).split('\n')))
for p in glob.glob('**/*.kt', recursive=True):
    t = read(p)
    if 'Text("AbsentMotion"' in t:
        write(p, t.replace('Text("AbsentMotion"', 'Text("Motion Loom"'))

# Required credit on the About screen
mark = 'Body(stringResource(R.string.about_licence_line))'
swap('shared/kotlin/app/absentmotion/ui/home/AboutScreen.kt', mark, mark +
     '\n            Spacer(Modifier.height(12.dp))\n            Body("Based on AbsentMotion by the AbsentMotion authors, https://github.com/Comett1225/AbsentMotion")')

# App icon
os.makedirs('android/src/main/res/drawable-nodpi', exist_ok=True)
subprocess.run(['curl', '-fsSL', '-o', 'android/src/main/res/drawable-nodpi/ml_icon.png',
    'https://raw.githubusercontent.com/%s/%s/motion-loom-app-icon.png' % (os.environ['GITHUB_REPOSITORY'], os.environ['GITHUB_SHA'])], check=True)
write('android/src/main/res/mipmap-anydpi-v26/ic_launcher.xml',
    '<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">\n'
    '  <background android:drawable="@drawable/ml_icon" />\n'
    '  <foreground android:drawable="@android:color/transparent" />\n'
    '</adaptive-icon>\n')

# Timeline design
tl = 'shared/kotlin/app/absentmotion/ui/editor/Timeline.kt'
swap(tl, 'if (deskLayout) 30.dp else 28.dp', 'if (deskLayout) 30.dp else 34.dp')   # taller tracks
swap(tl, 'if (deskLayout) 4.dp else 2.dp', 'if (deskLayout) 6.dp else 10.dp')      # rounded clips
swap(tl, 'PlayheadWidth = 1.5.dp', 'PlayheadWidth = 2.5.dp')
swap(tl, 'if (onBookmark) BookmarkColor else Am.OnDark, Offset(originX', 'if (onBookmark) BookmarkColor else Color(0xFF38E8D6), Offset(originX')  # teal playhead
swap(tl, 'PillColor get() = Am.Button', 'PillColor get() = Color(0xFF6C4CE0)')      # purple time label
swap(tl, 'PillNotch = 5.dp', 'PillNotch = 8.dp')
swap(tl, 'if (deskLayout) 4.dp else 1.dp).toPx()', 'if (deskLayout) 4.dp else 8.dp).toPx()')
swap('shared/kotlin/app/absentmotion/ui/theme/Am.kt', 'TimelineBg = Color(0xFF1C1E24),', 'TimelineBg = Color(0xFF17132E),')
print('Motion Loom changes applied')

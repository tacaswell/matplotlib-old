copy c:\windows\system\python22.dll .
c:\progra~1\pexports-0.42h\bin\pexports python22.dll > python22.def
c:\MinGW\bin\dlltool --dllname python22.dll --def python22.def --output-lib libpython22.a

copy libpython22.a c:\python22\libs
del python22.dll
del libpython22.a

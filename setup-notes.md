# ASAMS Setup Notes

Session from 11/28/2026 — initializing the repo and pushing to GitHub.

## Create project folder

```
C:\AI>md asams

C:\AI>cd asams
```

## Confirm empty directory

```
C:\AI\asams>dir
 Volume in drive C has no label.
 Volume Serial Number is 76EA-6B1C

 Directory of C:\AI\asams

11/28/2026  03:22 PM    <DIR>          .
11/28/2026  03:22 PM    <DIR>          ..
               0 File(s)              0 bytes
               2 Dir(s)  2,524,079,898,624 bytes free
```

## Create README and init Git

```
C:\AI\asams>echo "# asams" >> README.md

C:\AI\asams>git init
Initialized empty Git repository in C:/AI/asams/.git/

C:\AI\asams>git add README.md

C:\AI\asams>git commit -m "first commit"
[master (root-commit) 93b521b] first commit
 1 file changed, 1 insertion(+)
 create mode 100644 README.md

C:\AI\asams>git branch -M main
```

## Connect remote and push

```
C:\AI\asams>git remote add origin https://github.com/ajayprashar/asams.git

C:\AI\asams>git push -u origin main
Enumerating objects: 3, done.
Counting objects: 100% (3/3), done.
Writing objects: 100% (3/3), 218 bytes | 218.00 KiB/s, done.
Total 3 (delta 0), reused 0 (delta 0), pack-reused 0 (from 0)
To https://github.com/ajayprashar/asams.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.
```

## Verify contents and open in Cursor

```
C:\AI\asams>ls
'ls' is not recognized as an internal or external command,
operable program or batch file.

C:\AI\asams>dir
 Volume in drive C has no label.
 Volume Serial Number is 76EA-6B1C

 Directory of C:\AI\asams

11/28/2026  03:23 PM    <DIR>          .
11/28/2026  03:22 PM    <DIR>          ..
11/28/2026  03:22 PM                12 README.md
               1 File(s)             12 bytes
               2 Dir(s)  2,524,079,517,696 bytes free

C:\AI\asams>cursor .
```

## Notes

- `ls` is a Unix/PowerShell alias; in classic `cmd.exe` use `dir` instead.
- Remote: https://github.com/ajayprashar/asams.git
- Initial commit: `93b521b` on `main`

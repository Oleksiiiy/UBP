# Scaffold

`module_template/` is the UBP module template (TS v5.1 §6.4, D-008).
Template files use the `.py-tpl` extension so that tooling does not treat them as code.

Create a module (the target directory must exist):

```
mkdir ubp/<layer>/<name>
django-admin startapp --template scaffold/module_template --extension py,md <name> ubp/<layer>/<name>
```

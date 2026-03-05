# Git Practica

Proyecto de practica para aprender comandos de Git con un ejemplo real.

## Mini proyecto: Task Tracker CLI (Python)

### Ejecutar app
```bash
python src/task_cli.py add "Aprender git add"
python src/task_cli.py list
python src/task_cli.py done 1
python src/task_cli.py reopen 1
python src/task_cli.py edit 1 "Aprender git cherry-pick"
python src/task_cli.py stats
python src/task_cli.py delete 1
```

### Ejecutar tests
```bash
python -m unittest discover -s tests -p "test_*.py"
```

## Flujo Git sugerido
```bash
git switch -c feature/task-cli-v2
git add .
git commit -m "feat: add reopen delete and stats commands"
git push -u origin feature/task-cli-v2
```

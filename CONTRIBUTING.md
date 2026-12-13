# Help build WP OpenPlugins · Como contribuir

Write in English or Brazilian Portuguese. Use the portal issues for guide corrections or new plugin ideas. File plugin bugs in the individual project. Please include synthetic examples only.

Escreva em português ou inglês. Use as issues do portal para sugerir projetos e corrigir guias. Para erros de um plugin, use o repositório dele. Inclua somente exemplos fictícios.

## Local preview · Prévia local

Use Python 3.10+ from the repository root. No packages or API keys are needed.

```sh
python -B tools/build.py
python -B tools/check.py
python -m http.server 8080 --bind 127.0.0.1 --directory docs
```

Open http://127.0.0.1:8080/ and /pt-br/. Check the language switch on a phone and desktop.

Edit the bilingual text in [tools/build.py](tools/build.py) and styles in [site.css](docs/assets/site.css). Regenerate and commit the HTML and sitemap with your changes. A new project should include its repository, installation requirements, category, a tested action link and a practical guide in both languages.

Edite o conteúdo bilíngue no gerador e o visual no CSS. Gere novamente o HTML e o sitemap antes do commit. Para incluir um projeto, informe o repositório, requisitos, categoria, link de instalação testado e um guia prático nos dois idiomas.

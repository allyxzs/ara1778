.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1778 demo
grafico:
	./bin/ara1778 grafico assets/grafico.svg
serve:
	./bin/ara1778 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1778 grafico /tmp/ara1778-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1778-grafico-check.svg
	./bin/ara1778 demo > /dev/null
	./bin/ara1778 analyze exemplo/treino.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +

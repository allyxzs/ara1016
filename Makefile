.PHONY: build test demo grafico serve assets check clean

build:
	./bin/ara1016 --version

test:
	python3 -m unittest discover -s tests -v

demo:
	./bin/ara1016 demo

grafico:
	./bin/ara1016 grafico assets/grafico.svg

serve:
	./bin/ara1016 serve

assets:
	python3 tools/make_assets.py

check: test
	./bin/ara1016 grafico /tmp/grafico-1016.svg
	diff assets/grafico.svg /tmp/grafico-1016.svg
	./bin/ara1016 guide exemplo/perfil.json > /dev/null

clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +

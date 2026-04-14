.PHONY: setup extract normalize render-hwp render-textbook render-jeongcheosangi render index verify all clean

PY := uv run python

setup:
	uv sync

extract:
	$(PY) scripts/extract.py

normalize:
	$(PY) scripts/normalize.py

render-hwp:
	$(PY) scripts/render_hwp.py

render-textbook:
	$(PY) scripts/render_textbook.py

render-jeongcheosangi:
	$(PY) scripts/render_jeongcheosangi.py

render: render-jeongcheosangi render-hwp render-textbook

index:
	$(PY) scripts/build_index.py

verify:
	$(PY) scripts/verify.py

all: extract normalize render index verify

clean:
	rm -rf work/raw work/normalized

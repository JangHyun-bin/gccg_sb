.PHONY: setup extract normalize render-jeongcheosangi render index verify all clean test pull-sources viewer-install viewer-link-docs viewer-dev viewer-build viewer-preview viewer-check viewer-test

PY := uv run python

setup:
	uv sync

extract:
	$(PY) scripts/extract.py

normalize:
	$(PY) scripts/normalize.py

render-jeongcheosangi:
	$(PY) scripts/render_jeongcheosangi.py

# 독학사 render-hwp / render-textbook 은 archive/로 분리됨 (2026-05-11).
# 필요 시 archive/README.md 참고하여 복귀 가능.

render: render-jeongcheosangi

index:
	$(PY) scripts/build_index.py

verify:
	$(PY) scripts/verify.py

test:
	uv run pytest tests/ -v

pull-sources:
	@if [ -z "$(TOPIC)" ]; then echo "Usage: make pull-sources TOPIC=1_1_1_운영체제_개념"; exit 1; fi
	$(PY) scripts/pull_sources.py $(TOPIC)

all: extract normalize render index verify

clean:
	rm -rf work/raw work/normalized

# -- Viewer (Astro PWA) --

viewer-install:
	cd viewer && pnpm install

viewer-link-docs:
	$(PY) scripts/viewer_link_docs.py

viewer-dev:
	cd viewer && pnpm dev

viewer-build:
	cd viewer && pnpm build

viewer-preview:
	cd viewer && pnpm preview

viewer-check:
	cd viewer && pnpm check

viewer-test:
	cd viewer && pnpm test

run:
	python3 release_notify.py

test:
	python3 tests/test_smoke.py

lint:
	python3 -m py_compile release_notify.py

.PHONY: run test lint

.PHONY: download backtest dryrun lookahead recursive hyperopt test tournament report

download backtest lookahead recursive hyperopt:
	docker compose run --rm lab $@ $(ARGS)

dryrun:
	docker compose run --rm --service-ports lab dryrun $(ARGS)

test:
	docker compose run --rm -T -v ./tests:/freqtrade/tests:ro -v ./tournament:/freqtrade/tournament:ro --entrypoint sh lab -c \
	  "pip install --quiet --user 'pytest==8.*' && python3 -m pytest -q -p no:cacheprovider /freqtrade/tests"

# Bot-Turnier lokal: alle vier Gruppen parallel, Laufzeit in Sekunden (Standard 24 h).
SECONDS_RUN ?= 86400
tournament:
	chmod -R a+w user_data
	for g in h032 h033 h034 h035; do python3 tournament/run_group.py $$g $(SECONDS_RUN) & done; wait

report:
	python3 tournament/report.py user_data/tournament/state user_data/tournament/report

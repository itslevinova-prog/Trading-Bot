.PHONY: download backtest dryrun lookahead recursive hyperopt test

download backtest lookahead recursive hyperopt:
	docker compose run --rm lab $@ $(ARGS)

dryrun:
	docker compose run --rm --service-ports lab dryrun $(ARGS)

test:
	docker compose run --rm -T -v ./tests:/freqtrade/tests:ro --entrypoint sh lab -c \
	  "pip install --quiet --user 'pytest==8.*' && python3 -m pytest -q -p no:cacheprovider /freqtrade/tests"

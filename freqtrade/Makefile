.PHONY: download backtest dryrun lookahead

download backtest lookahead:
	docker compose run --rm lab $@ $(ARGS)

dryrun:
	docker compose run --rm --service-ports lab dryrun

# ASX take-private LBO — data pipeline orchestration
PY = python

.PHONY: install extract screen transform refresh model verify all clean

install:
	$(PY) -m pip install -r requirements.txt

extract:            ## pull ASX master list + RBA rate + all-company fundamentals (resumable)
	$(PY) -m src.extract.asx_listed
	$(PY) -m src.extract.rba
	$(PY) -m src.extract.asx_financials

consolidate:        ## rebuild fundamentals.csv from whatever is cached so far
	$(PY) -m src.extract.asx_financials --consolidate-only

screen:             ## Stage 0 + Stage 1 screens from downloaded data
	$(PY) -m src.transform.score_industries
	$(PY) -m src.transform.score_companies

model:              ## (re)build the Excel LBO model from the selected target's real data
	$(PY) build_lbo.py

refresh: screen model   ## screens -> select target -> rebuild model on real data

verify:             ## headless recalculation self-check of the model
	$(PY) verify_model.py

all: extract screen model verify

clean:
	rm -rf data/raw/fundamentals/*.json data/raw/*.csv

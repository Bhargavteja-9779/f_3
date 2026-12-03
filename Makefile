.PHONY: setup data quick test full results manuscript all
setup: ; bash scripts/setup_env.sh
data: ; python scripts/get_data.py
quick: ; python run_all.py --mode quick
test: ; pytest -q tests
full: ; python run_all.py --mode full
results:
	python scripts/aggregate.py && python scripts/aggregate_secondary.py && python scripts/analysis_distance.py
	python scripts/diag_enviromic.py && python scripts/grid_edge.py && python scripts/analysis_loyo.py && python scripts/analysis_width_frontier.py
	python scripts/make_tables.py && python scripts/make_figures.py && cd scripts && python make_fig1.py
manuscript:
	python scripts/data_summary.py && python scripts/render_manuscript.py && python scripts/check_numbers.py
	python scripts/style_lint.py manuscript/build/manuscript.md
	python scripts/build_docx.py --pdf && python scripts/build_supplementary.py
all: setup data test quick results manuscript

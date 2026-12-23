NAME=$(shell basename $(PWD))

PYTHON:=3.12

DOCKER_COMPOSE_FILE=docker-compose.yml
DOCKER_COMPOSE=docker compose -f ${DOCKER_COMPOSE_FILE}

DOCKER=docker run \
	   --rm -it \
	   --name $(NAME)-tests \
	   -v $(PWD):/$(NAME) \
	   --rm $(NAME):latest

.PHONY: docker
docker:
	docker build \
	--build-arg PYTHON=$(PYTHON) \
	--build-arg NAME=$(NAME) \
	-t $(NAME):latest \
	-f Dockerfile \
	.

.PHONY: start_dev_env
start_dev_env:
	${DOCKER_COMPOSE} \
		up -d

.PHONY: stop_dev_env
stop_dev_env:
	${DOCKER_COMPOSE} \
		down
.PHONY: pytest
pytest:
	rm -f docs/source/tutorials/out_files/*.txt
	uv run pytest --nbval -vs ${ARGS} tests docs/source/tutorials

.PHONY: format
format:
	uv run ruff format --check .

.PHONY: ruff
ruff:
	uv run ruff check .

.PHONY: mypy
mypy:
	uv run mypy nornir_utils tests/typing

.PHONY: tests
tests: format ruff mypy pytest

.PHONY: wheel
wheel:
	uv build --force-pep517
	uv run --no-project --isolated --with "dist/nornir_utils-$$(uv version --short)-py3-none-any.whl" \
		python -I -c "from nornir_utils.plugins.tasks.networking import atcp_ping, tcp_ping"

.PHONY:
jupyter:
	uv run jupyter notebook --no-browser

.PHONY: docker-tests
docker-tests: docker
	$(DOCKER) make tests

.PHONY: docker-jupyter
docker-jupyter:
	docker run \
	--name $(NAME)-jupyter --rm \
	-v $(PWD):/$(NAME) \
	-p 8888:8888 \
	$(NAME):latest \
		jupyter notebook \
			--allow-root \
			--ip 0.0.0.0

.PHONY: docs
docs:
	make -C docs html

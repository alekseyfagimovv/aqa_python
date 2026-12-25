FROM microsoft.com

WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN pip install --no-cache-dir uv && uv sync --frozen

COPY . .
CMD ["uv", "run", "pytest", "--alluredir=allure-results"]

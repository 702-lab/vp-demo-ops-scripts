"""Demo ops script. Old dependency versions are pinned on purpose so VulnPilot finds them."""

import sys

import requests
import yaml
from jinja2 import Template


def main() -> None:
    """Render a deploy config from a YAML file and post it to the internal config service."""
    values = yaml.safe_load(open(sys.argv[1]))
    rendered = Template(open("deploy.j2").read()).render(**values)
    requests.post("http://config.internal/apply", data=rendered, timeout=5)


if __name__ == "__main__":
    main()

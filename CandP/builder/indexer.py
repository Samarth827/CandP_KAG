# Copyright 2023 OpenSPG Authors
#
# Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except
# in compliance with the License. You may obtain a copy of the License at
#
# http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software distributed under the License
# is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express
# or implied.
# Copyright 2023 OpenSPG Authors
#
# Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except
# in compliance with the License. You may obtain a copy of the License at
#
# http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software distributed under the License
# is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express
# or implied.

# Load .env so OPENROUTER_API_KEY is available for kag_config.yaml
try:
    from dotenv import load_dotenv
    from pathlib import Path
    for p in Path(__file__).resolve().parents:
        env_file = p / ".env"
        if env_file.exists():
            load_dotenv(env_file)
            break
except ImportError:
    pass

import os
import logging
import time
from kag.common.registry import import_modules_from_path
from kag.builder.runner import BuilderChainRunner
from kag.interface import LLMClient

logger = logging.getLogger(__name__)


def buildKB(dir_path):
    from kag.common.conf import KAG_CONFIG

    start = time.time()
    runner = BuilderChainRunner.from_config(
        KAG_CONFIG.all_config["kag_builder_pipeline"]
    )
    runner.invoke(dir_path)
    end = time.time()

    # Get token usage statistics
    token_meter = LLMClient.get_token_meter()
    stat = token_meter.to_dict()
    
    logger.info(f"\n\nbuildKB successfully for {dir_path}\n\n")
    logger.info(f"Time cost: {end - start:.2f} seconds")
    logger.info(f"Token cost: {stat}")
    
    return {"time_cost": end - start, "token_cost": stat}


if __name__ == "__main__":
    dir_path = os.path.dirname(os.path.abspath(__file__))
    
    import_modules_from_path(dir_path)
    file_path = os.path.join(dir_path, "data", "crime_and_punishment.txt")
    buildKB(file_path)


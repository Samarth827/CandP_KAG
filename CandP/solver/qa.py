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

import asyncio
import logging
from kag.common.conf import KAG_CONFIG
from kag.interface import SolverPipelineABC
from kag.solver.reporter.trace_log_reporter import TraceLogReporter

logger = logging.getLogger()


async def qa(query):
    """
    Query the Crime and Punishment knowledge graph.
    
    Args:
        query: Natural language question about the novel
        
    Returns:
        Answer from the KAG solver
    """
    reporter: TraceLogReporter = TraceLogReporter()
    resp = SolverPipelineABC.from_config(KAG_CONFIG.all_config["kag_solver_pipeline"])
    answer = await resp.ainvoke(query, reporter=reporter)

    logger.info(f"\n\nAnswer for '{query}': {answer}\n\n")

    info, status = reporter.generate_report_data()
    logger.info(f"Trace log info: {info.to_dict()}")
    return answer


if __name__ == "__main__":
    # Example queries about Crime and Punishment
    queries = [
        "Who is Raskolnikov?",
        "What is the relationship between Raskolnikov and Sonya?",
        "What events involve the murder?",
        "What are the main philosophical concepts discussed in the novel?",
        "Where does Raskolnikov live?",
    ]
    
    for q in queries:
        print(f"\n{'='*60}")
        print(f"Question: {q}")
        print(f"{'='*60}")
        answer = asyncio.run(qa(q))
        print(f"Answer: {answer}\n")



# -*- coding: utf-8 -*-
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

import json
from typing import List

from kag.interface import PromptABC


@PromptABC.register("crime_triple")
class CrimeAndPunishmentTriplePrompt(PromptABC):
    template_en = """
{
    "instruction": "You are an expert in open information extraction (OpenIE) specializing in literary texts, particularly 'Crime and Punishment'. Extract relationships (subject-predicate-object triples) from the text. Pay special attention to: 1) Character relationships and interactions, 2) Character actions and motivations, 3) Events involving characters, 4) Locations where events occur, 5) Philosophical concepts discussed by characters. Each triple should contain at least one, preferably two, entities from the entity_list. Clearly resolve pronouns to specific character names (e.g., 'he' referring to Raskolnikov should be resolved to 'Raskolnikov'). Extract relationships that capture the psychological, moral, and narrative elements of the novel. Respond in JSON format with triples as shown in the example.",
    "entity_list": $entity_list,
    "input": "$input",
    "example": {
        "input": "Raskolnikov walked slowly towards the bridge. He was thinking about the old pawnbroker and the crime he was planning. Sonya lived in a small room with her family. The murder took place in the pawnbroker's apartment.",
        "entity_list": [
            {
                "name": "Raskolnikov",
                "category": "Person"
            },
            {
                "name": "Sonya",
                "category": "Person"
            },
            {
                "name": "old pawnbroker",
                "category": "Person"
            },
            {
                "name": "bridge",
                "category": "Location"
            },
            {
                "name": "pawnbroker's apartment",
                "category": "Location"
            },
            {
                "name": "murder",
                "category": "Event"
            }
        ],
        "output": [
            [
                "Raskolnikov",
                "walked towards",
                "bridge"
            ],
            [
                "Raskolnikov",
                "thinking about",
                "old pawnbroker"
            ],
            [
                "Raskolnikov",
                "planning",
                "crime"
            ],
            [
                "Sonya",
                "lives in",
                "small room"
            ],
            [
                "murder",
                "took place in",
                "pawnbroker's apartment"
            ],
            [
                "Raskolnikov",
                "planning",
                "murder"
            ]
        ]
    }
}    
    """

    template_zh = template_en  # Use English template for both

    @property
    def template_variables(self) -> List[str]:
        return ["entity_list", "input"]

    def parse_response(self, response: str, **kwargs):
        rsp = response
        if isinstance(rsp, str):
            rsp = json.loads(rsp)
        if isinstance(rsp, dict) and "output" in rsp:
            rsp = rsp["output"]
        if isinstance(rsp, dict) and "triples" in rsp:
            triples = rsp["triples"]
        else:
            triples = rsp

        standardized_triples = []
        for triple in triples:
            if isinstance(triple, list):
                standardized_triples.append(triple)
            elif isinstance(triple, dict):
                s = triple.get("subject")
                p = triple.get("predicate")
                o = triple.get("object")
                if s and p and o:
                    standardized_triples.append([s, p, o])

        return standardized_triples


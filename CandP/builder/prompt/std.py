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


@PromptABC.register("crime_std")
class CrimeAndPunishmentStandardizationPrompt(PromptABC):
    template_en = """
{
    "instruction": "You are standardizing entities extracted from Fyodor Dostoevsky's 'Crime and Punishment'. The text contains Russian names in English translation. Standardize entity names to their canonical forms: 1) For Russian characters, use the most common English transliteration (e.g., 'Rodion' or 'Rodya' should standardize to 'Raskolnikov' if referring to the main character), 2) For locations, use full names when abbreviations are used (e.g., 'S. Place' might be 'Stolyarny Place' or similar), 3) For concepts, use standard philosophical terms. Entities with the same meaning must have ONE official name. Please respond in JSON format as shown in the example, without additional explanation.",
    "example": {
        "input": "Raskolnikov visited the old pawnbroker. He had been thinking about the crime for weeks. Rodya felt conflicted about his actions.",
        "named_entities": [
            {"name": "Raskolnikov", "category": "Person"},
            {"name": "old pawnbroker", "category": "Person"},
            {"name": "Rodya", "category": "Person"},
            {"name": "crime", "category": "Event"}
        ],
        "output": [
            {
                "name": "Raskolnikov",
                "category": "Person",
                "official_name": "Rodion Romanovich Raskolnikov"
            },
            {
                "name": "old pawnbroker",
                "category": "Person",
                "official_name": "Alyona Ivanovna"
            },
            {
                "name": "Rodya",
                "category": "Person",
                "official_name": "Rodion Romanovich Raskolnikov"
            },
            {
                "name": "crime",
                "category": "Event",
                "official_name": "the murder"
            }
        ]
    },
    "input": "$input",
    "named_entities": $named_entities
}
    """

    template_zh = template_en  # Use English template for both

    @property
    def template_variables(self) -> List[str]:
        return ["input", "named_entities"]

    def parse_response(self, response: str, **kwargs):
        rsp = response
        if isinstance(rsp, str):
            rsp = json.loads(rsp)
        if isinstance(rsp, dict) and "output" in rsp:
            rsp = rsp["output"]
        if isinstance(rsp, dict) and "named_entities" in rsp:
            standardized_entity = rsp["named_entities"]
        else:
            standardized_entity = rsp
        entities_with_offical_name = set()
        merged = []
        entities = kwargs.get("named_entities", [])

        # The caller does not have a unified input data structure, so multiple structures are treated uniformly here
        if "entities" in entities:
            entities = entities["entities"]
        if isinstance(entities, dict):
            _entities = []
            for category in entities:
                _e = entities[category]
                if isinstance(_e, list):
                    for _e2 in _e:
                        _entities.append({"name": _e2, "category": category})
                elif isinstance(_e, str):
                    _entities.append({"name": _e, "category": category})
                else:
                    pass

        for entity in standardized_entity:
            merged.append(entity)
            entities_with_offical_name.add(entity["name"])
        # in case llm ignores some entities
        for entity in entities:
            # Ignore entities without a name attribute
            if "name" in entity and entity["name"] not in entities_with_offical_name:
                entity["official_name"] = entity["name"]
                merged.append(entity)
        return merged


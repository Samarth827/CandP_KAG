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
from string import Template
from typing import List
from kag.interface import PromptABC
from knext.schema.client import SchemaClient
from knext.schema.model.base import SpgTypeEnum


@PromptABC.register("crime_ner")
class CrimeAndPunishmentNERPrompt(PromptABC):
    template_en = """
    {
    "instruction": "You are an expert entity extraction system specialized in analyzing literary texts, particularly Fyodor Dostoevsky's 'Crime and Punishment'. Extract all important entities from the text, paying special attention to: 1) Russian character names (e.g., Raskolnikov, Sonya, Porfiry Petrovich) - preserve their full names and common variations, 2) Locations in St. Petersburg with specific addresses, 3) Philosophical concepts and moral themes, 4) Key events and plot points, 5) Significant objects and symbols. For each entity, provide: name, type, category (must match schema), and a descriptive explanation. The description should be based on the context and your knowledge of the novel. Note: Type refers to a specific classification (e.g., Student, Detective, Pawnbroker), while category is a broader group (e.g., Person, Location, Event, Concept). Return an empty list if no entities match the schema categories. Please respond in JSON format.",
    "schema": $schema,
    "example": [
        {
            "input": "On an exceptionally hot evening early in July a young man came out of the garret in which he lodged in S. Place and walked slowly, as though in hesitation, towards K. bridge. He had successfully avoided meeting his landlady on the staircase. His garret was under the roof of a high, five-storied house and was more like a cupboard than a room. The landlady who provided him with garret, dinners, and attendance, lived on the floor below, and every time he went out he was obliged to pass her kitchen, the door of which invariably stood open. And each time he passed, the young man had a sick, frightened feeling, which made him scowl and feel ashamed. He was hopelessly in debt to his landlady, and was afraid of meeting her.",
            "output": [
                        {
                            "name": "Raskolnikov",
                            "type": "Student",
                            "category": "Person",
                            "description": "The protagonist of Crime and Punishment, a former law student living in poverty in St. Petersburg, struggling with moral and philosophical dilemmas."
                        },
                        {
                            "name": "S. Place",
                            "type": "Street",
                            "category": "Location",
                            "description": "A street in St. Petersburg where Raskolnikov lives in a garret."
                        },
                        {
                            "name": "K. bridge",
                            "type": "Bridge",
                            "category": "Location",
                            "description": "A bridge in St. Petersburg that Raskolnikov walks towards."
                        },
                        {
                            "name": "garret",
                            "type": "Room",
                            "category": "Location",
                            "description": "Raskolnikov's small, cramped living quarters under the roof of a five-storied house."
                        },
                        {
                            "name": "landlady",
                            "type": "Landlord",
                            "category": "Person",
                            "description": "The woman who rents the garret to Raskolnikov and provides him with meals, to whom he owes money."
                        }
                    ]
        }
    ],
    "input": "$input"
}    
        """

    template_zh = template_en  # Use English template for both

    def __init__(self, language: str = "", **kwargs):
        super().__init__(language, **kwargs)
        project_schema = SchemaClient(
            host_addr=self.kag_project_config.host_addr,
            project_id=self.kag_project_config.project_id,
        ).load()
        self.schema = []
        for name, value in project_schema.items():
            # filter out index types
            if value.spg_type_enum != SpgTypeEnum.Index:
                self.schema.append(name)

        self.template = Template(self.template).safe_substitute(
            schema=json.dumps(self.schema)
        )

    @property
    def template_variables(self) -> List[str]:
        return ["input"]

    def parse_response(self, response: str, **kwargs):
        rsp = response
        if isinstance(rsp, str):
            rsp = json.loads(rsp)
        if isinstance(rsp, dict) and "output" in rsp:
            rsp = rsp["output"]
        if isinstance(rsp, dict) and "named_entities" in rsp:
            entities = rsp["named_entities"]
        else:
            entities = rsp

        return entities

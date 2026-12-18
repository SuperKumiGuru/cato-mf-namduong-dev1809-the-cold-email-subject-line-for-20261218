#!/usr/bin/env python3
# A role-and-company targeted cold-email subject line template with concrete benefit metric.
"""Write a reusable cold-email subject-line formula and filled example to /output/entry.txt."""

import os


def write_entry():
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    # Template uses one dash-embedded formula with three recipient slots + one offer slot.
    # Real company (Shopify) and concrete metric (22% fulfillment savings) demonstrate real specifics.
    text = ('Formula: "{first_name}, {benefit} for {role}@{company}"\n'
            "Example: \"Sarah, cut fulfillment costs by 22% for VP ops@Shopify\"")


    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    write_entry()

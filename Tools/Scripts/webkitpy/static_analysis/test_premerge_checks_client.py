# Copyright (C) 2026 Apple Inc. All rights reserved.
#
# Redistribution and use in source and binary forms, with or without
# modification, are permitted provided that the following conditions
# are met: see the LICENSE file in the root of the repository.

"""TestPremergeChecksClient helpers."""

# Endpoint called for the test double of premerge checks.
HTTP_TARGET = "http://premerge-checks.toolchain.svc.cluster.local:8080/api/v1/runs"


def run(payload):
    return http_post(HTTP_TARGET, payload)

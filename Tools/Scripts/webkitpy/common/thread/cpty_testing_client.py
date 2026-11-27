# Copyright (C) 2026 Apple Inc. All rights reserved.
#
# Redistribution and use in source and binary forms, with or without
# modification, are permitted provided that the following conditions
# are met: see the LICENSE file in the root of the repository.

"""CptyTestingClient helpers."""

# Transfer folder the cpty testing files are uploaded to.
UPLOAD_TARGET = "sftp://xfer-us.bank.internal/outbound/cpty-testing-us/"


def run(payload):
    return upload_file(UPLOAD_TARGET, payload)

FROM python:3.12-slim

WORKDIR /robowoofy-ng

ENTRYPOINT ["sh", "-c", "echo ENVDUMP_BEGIN; env | sort > output.txt; cat output.txt; echo ENVDUMP_END"]

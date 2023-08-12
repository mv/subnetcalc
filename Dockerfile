#
# 2023-08-12   python:3.11.4-alpine3.18
#

FROM python:3.11.4-alpine3.18

COPY src  build/src
COPY bin  build/bin
COPY data build/data

WORKDIR /build

ENV PATH=/build/bin:${PATH}

CMD [ "subnetcalc" ]

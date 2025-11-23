import argparse

parser = argparse.ArgumentParser(
    description="Program that applies a statistical model to streams of data"
)

parser.add_argument("s", type=int, help="A value from 0 - 1 that determines how sensitive the model will be")
parser.add_argument("stream1", type=int, help="Data Stream 1 Name")
parser.add_argument("stream2", type=int, help="Data Stream 2 Name")

args = parser.parse_args()

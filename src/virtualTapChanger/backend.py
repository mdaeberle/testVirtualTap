import asyncio
from click.testing import CliRunner
from rest_client.cli import cli

HOST = '172.16.104.20'
USERNAME = 'debug'
PASSWORD = 'a'


def ensure_event_loop():
    """Ensure an event loop exists for async CLI commands (required in Python 3.10+)"""
    try:
        asyncio.get_event_loop()
    except RuntimeError:
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)


def invoke_cli(*command_args):
    """
    Invoke the REST client CLI with common options and error handling.

    Args:
        *command_args: CLI command and arguments (e.g., 'ping-noauth' or 'ws', 'list', '/path')
    """
    ensure_event_loop()

    runner = CliRunner()
    full_args = [
        '--host', HOST,
        '--username', USERNAME,
        '--password', PASSWORD,
        *command_args
    ]

    result = runner.invoke(cli, full_args)
    print("Output:", result.output)

    if result.exception:
        print("Exception:", result.exception)
        import traceback
        traceback.print_exception(
            type(result.exception), result.exception, result.exception.__traceback__)

    return result


def test_do_ping():
    invoke_cli('ping-noauth')


def do_check_files():
    invoke_cli('ws', 'list', '/localDevice/cardMan')


if __name__ == '__main__':
    do_check_files()

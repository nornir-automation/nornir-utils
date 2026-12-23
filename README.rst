.. image:: https://img.shields.io/badge/docs-passing-green.svg
   :target: https://nornir.tech/nornir-utils/
   :alt: Documentation

.. image:: https://github.com/nornir-automation/nornir-utils/workflows/test_nornir_utils/badge.svg
   :target: https://github.com/nornir-automation/nornir-utils/actions?query=workflow%3Atest_nornir_utils
   :alt: test_nornir_utils

nornir_utils
============

Collection of simple plugins for `nornir <https://github.com/nornir-automation/nornir/>`_

Installation
------------

Python 3.10 through 3.15 are supported. Version 0.4.0 is the last release
that supports Python 3.10.

.. code::

    pip install nornir_utils

Plugins
-------

Inventory
_________

* **YAMLInventory** - Create an inventory from yaml files
* **load_credentials** - Transform function to load credentials from venv

Functions
_________

* **print_result** - Formats nicely and prints results on stdout.
* **print_title** - Formats nicely a title and prints it on stdout.

Processors
__________

* **PrintResult** - Formats nicely and prints results on stdout as soon as they are made available.

Tasks
_____

Data:

* **echo_data** - Dummy task that echoes the data passed to it.
* **load_json** - Load a JSON file.
* **load_yaml** - Load a YAML file.

Files:

* **write_file** - Writes content to files

Networking:

* **tcp_ping** - Tests connectivity to TCP ports.
* **atcp_ping** - Tests TCP ports concurrently with Nornir 3.7 or later.

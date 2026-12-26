======
Client
======

aiosend is |python| python implementation for `Crypto Pay API <https://cr.bot/api/en/crypto-pay>`_.

* **Tools** - additional functionality.
* **Shortcut methods** - shortcut type methods.
* **Session** - http session implementation.

.. |python| image:: ../_static/python.png
    :width: 16px
    :alt: python

.. toctree::

    tools
    shortcuts
    di
    hints_warns
    session

Creating a client
-----------------

Pass the API token first. The second argument, ``network``, defaults to ``MAINNET``. All other arguments are keyword-only.

.. code-block:: python

    from aiosend import CryptoPay, TESTNET

    cp = CryptoPay("TESTNET_TOKEN", TESTNET, timeout=30)

The default session class is ``AiohttpSession``, and the default request timeout is 300 seconds.

Use ``webhook_manager`` to select a webhook manager and ``polling_config`` to configure polling. Extra keyword arguments are available to handlers.

The client checks the token on startup by default. See :ref:`client-token-validation` for details on ``validate_token=False``.

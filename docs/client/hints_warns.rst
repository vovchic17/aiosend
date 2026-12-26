=======================
Type hints and warnings
=======================

Literal type hints
------------------

**aiosend** provides rich typing that allows you not
to remember the values of the enumerated parameters.

.. image:: ../_static/literalth_1.png
.. image:: ../_static/literalth_2.png

Wrong net warning
-----------------

**aiosend** will warn you if you are using the wrong net.

.. code-block:: python
    
    from aiosend import CryptoPay, TESTNET
    cp = CryptoPay("MAINNET token", TESTNET)

.. code-block:: bash

    aiosend.exceptions.WrongNetworkError: Authorization failed.
    Token is served by the MAINNET, you are using TESTNET

.. _client-token-validation:

Token validation
----------------

By default, ``CryptoPay`` checks the token and network during initialization. Pass ``validate_token=False`` to skip this check.

.. code-block:: python

    from aiosend import CryptoPay

    cp = CryptoPay("TOKEN", validate_token=False)

With validation disabled, the constructor skips the API request and the ``WrongNetworkError`` check. API calls still require a valid token for the selected network.

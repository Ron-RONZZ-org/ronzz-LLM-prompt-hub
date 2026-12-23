- Define custom error classes in one centralised location (see existing module if already defined)
- **Fatal errors** — always raise with a specific error type and clear message; never use generic exceptions or swallow silently.
- **Non-fatal errors** — never swallow silently (`except: pass` is forbidden). Log at WARNING level with diagnostic context so failures are observable without crashing.
- **Never silently drop extraneous arguments.** A function, CLI parser, or config loader that receives extra/unknown arguments (`**kwargs`, unknown flags, unmatched keys) must not discard them quietly. If the extra argument is an error, raise a specific error; if tolerating it is intentional, log at WARNING with the ignored argument names and caller context.
- Examples:
  ```
  # BAD — swallowed, invisible
  except: pass

  # BAD — generic, no context
  except Exception: log("error")

  # BAD — fatal error silently downgraded to log
  except ValidationError: log.warning("invalid input")

  # GOOD — fatal, specific, informative
  except ValidationError as e:
      raise InvalidConfigError(f"bad value for {key}: {e}")

  # GOOD — non-fatal, logged with context
  except TimeoutError:
      log.warning("request to %s timed out after %ds", url, timeout)
  ```

  ```
  # BAD — unknown kwargs dropped silently
  def handler(name, **kwargs):
      return process(name)

  # GOOD — non-fatal, warned with context
  def handler(name, **kwargs):
      if kwargs:
          log.warning("handler %s ignoring unknown arguments: %s", name, sorted(kwargs))
      return process(name)

  # GOOD — fatal, specific
  def configure(unknown_option):
      raise ConfigurationError(f"unrecognized option: {unknown_option}")
  ```

#### Teams and enterprises

# Single tenant deployment

By default, Grok Bot and Grok Build run in a multi-tenant environment with Enterprise
[admin controls](/grok-bot/teams-and-enterprises#admin-controls). A single
tenant deployment gives your organization its own copy of the application stack
behind Grok Bot and Grok Build. It runs in a dedicated environment,
isolated from every other customer, and SpaceXSI operates and upgrades it for you.

\[Figure: Single tenant deployment for Grok Bot and Grok Build. Your members sign in through your identity provider and reach your tenant, a dedicated AWS account and VPC that holds the Grok Bot and Grok Build services, Cloud Agents, tenant data, customer-managed keys, audit logs, and an inference proxy. Your network can connect to the tenant over optional private connectivity, and SpaceXSI operators reach it only through just-in-time, logged access. Outbound traffic can be limited to destinations you allow, and model requests go through the inference proxy to shared model capacity that SpaceXSI manages.]

## What single tenant adds

Security reviews for agents tend to ask for the same things: an isolated
environment, data stored inside it, and encryption with customer-managed keys.
Single tenant provides those while SpaceXSI operates the tenant, so product
updates reach it without work on your side.

* Support for your identity provider, such as Okta or Entra ID. Multi-factor
  authentication comes from your IdP.
* Your conversation data, bot memory, files, and connector data are stored in
  the tenant. Its applications and data stores aren't shared with other
  customers or with the multi-tenant service.
* Optional private connectivity to your network, such as AWS PrivateLink.
* Outbound traffic can be limited to destinations you allow, and inbound access
  can be limited to your IP ranges.
* Customer-managed encryption keys, so you control key rotation and access.
* Audit logs are stored in the tenant.
* Agents send model requests through an inference proxy inside the tenant to
  SpaceXSI managed model capacity, which is shared across customers.
* Support for Cloud Agents in the single tenant.
* SpaceXSI operators have no standing access to the tenant. When maintenance
  or support needs access, it's granted just-in-time and logged.

Members connect with the Grok Bot and Grok Build desktop apps. Mobile isn't
supported.

For Grok Build, if you want Cloud Agents to run their tool calls on machines in
your own network, see
[Self-hosted machines](/build/agents-window/cloud-agent/self-hosted).

To find out whether a single tenant deployment fits your organization,
[contact sales](https://cursor.com/contact-sales?source=docs-deployment).

## Related pages

* [Grok Bot for teams and enterprises](/grok-bot/teams-and-enterprises)
* [Grok Bot security](/grok-bot/security)
* [Security and privacy hardening for Grok Build](/build/agents-window/enterprise/security-hardening)

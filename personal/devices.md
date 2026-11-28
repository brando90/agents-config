# Brando's Devices Registry

Personal hardware identifiers for Brando Miranda's assistants. This is the GitHub copy in the AC repo, [brando90/agents-config](https://github.com/brando90/agents-config). The Google Drive copy is [Brando's Devices Registry](https://docs.google.com/document/d/1ColRttFcRrmNbv60T3LDzYCTZmg2Jq3nT7nN_t4ASog/edit?usp=drivesdk).

**Last updated:** November 28, 2026 (America/Los_Angeles).

**Rules for agents:** MAC addresses and serial numbers are identifiers, not passwords. Do not add passwords, Wi-Fi passphrases, SUNet passwords, membership activation codes, or payment details to this registry. If a field was not found in a primary source, it is marked unknown — do not invent a value.

This repository is public, so this file omits home addresses, phone numbers, and secrets.

---

## iPad (A16)

- **Name:** Brando's iPad
- **Model:** iPad (A16)
- **Model number:** MD3Y4LL/A
- **OS:** iPadOS 27.2.1
- **Capacity:** 128 GB
- **Serial number:** M32RF7M625
- **Wi-Fi MAC address:** 48:35:AB:7E:EF:AE
- **Bluetooth address:** 48:35:AB:80:6A:B3
- **Apple Limited Warranty expires:** November 14, 2027
- **AppleCare+:** Eligible as of November 28, 2026, with 48 days left to add accidental-damage coverage
- **Purpose:** Bought in November 2026 for ADHD systems and notes
- **Source:** Settings > About screenshots, November 28, 2026

### Network

- **Preferred campus Wi-Fi:** eduroam. Username: `brando9@stanford.edu`. Password: SUNet password (do not store the password here). Trust the `radius-cert.stanford.edu` certificate. Keep Auto-Join on for eduroam.
- **Stanford SSID (NetDB registration):** A registration ticket was being submitted on November 28, 2026, so the iPad can also auto-join the "Stanford" network. Before registration, turn **Private Wi-Fi Address** off for the "Stanford" SSID, otherwise the iPad presents a changing MAC and the registration will not match. The hardware Wi-Fi MAC to register is 48:35:AB:7E:EF:AE.
- **SUNet ID:** brando9

---

## Eight Sleep Pod 6 US Full Cover + Hub

- **App name:** Your Pod
- **Product:** Eight Sleep Pod 6, US Full Cover + Hub
- **Product type (Eight Sleep connector, Nov 28, 2026):** Pod6
- **Sleep side (connector):** solo
- **Timezone (connector):** America/Los_Angeles
- **Away mode (connector, Nov 28, 2026):** off
- **Online (connector, morning of Nov 28, 2026, America/Los_Angeles):** yes
- **Order number:** 8S.O25P.Y9JA
- **Invoice:** dated October 26, 2026 (also in Drive: [eight-sleep-invoice-8S.O25P.Y9JA.pdf](https://drive.google.com/file/d/1mqRYIlZj0dO0wsnDuaHJQj1CNCDNZm1u/view?usp=drivesdk)). Stripe receipt timestamp is October 25, 2026, 5:25 PM PT (8:25 PM EDT).
- **Items on the invoice:** Pod 6 US Full (cover + hub) and Autopilot (Enhanced) Yearly membership
- **Delivered:** November 13, 2026 (America/Los_Angeles). Eight Sleep delivery email for the Hub was sent at 4:57 PM PT that day and lists the delivery date as Friday, November 13.
- **Hub tracking:** TBA336364470301 (Amazon Shipping)
- **Cover tracking:** D10017862057768 (OnTrac)
- **Compatibility:** Full Cover is not compatible with the Eight Sleep Pod Blanket (confirmed by Eight Sleep support, November 27, 2026)
- **Hub Wi-Fi MAC (canonical, use this):** 70:B6:51:04:9B:CE. Eight Sleep support (Megan, November 15, 2026) gave this address for Stanford registration, and it is the address later confirmed as registered. The Pod then joined the "Stanford" network from the Eight Sleep app with the password left blank.
- **Hub Wi-Fi MAC typo (do not use):** 70:B6:51:84:9B:CE appeared in an earlier November 14, 2026 ticket draft as "shown in the app." That value differs by one character from the address Eight Sleep and Stanford registration used successfully.
- **Serial number:** unknown (check Eight Sleep app > Settings > Device)
- **Firmware:** unknown (check Eight Sleep app > Settings > Device)
- **Warranty expiration:** unknown (check Eight Sleep app > Settings > Device, or support). A warranty term was not stated on the invoice or in the order/shipping emails reviewed.
- **Autopilot membership:** Autopilot (Enhanced) Yearly was purchased with the order. Renewal date: unknown.

### Stanford Wi-Fi (Hub)

- Registered as a browserless device at [rnt.stanford.edu](https://rnt.stanford.edu) using MAC 70:B6:51:04:9B:CE.
- In the Eight Sleep app, select the **Stanford** network and leave the password blank.
- Stanford Services ticket: INC02661123 ("Please manually register Eight Sleep Pod 6: MAC not detected"). On November 20, 2026, Student Technical Support said the device was registered and the Pod was connecting. On November 24, 2026, Brando asked that the ticket stay open until overnight connectivity was confirmed. No later ticket close-out was found as of November 28, 2026.

### Related order (not this device)

Queen Pod Blanket order **#8S.S1FY.3Z44** was placed November 27, 2026, and is incompatible with the Full Cover. Cancellation and refund were requested the same day. Confirmation of the cancel: unknown as of November 28, 2026. Do not treat this as a device Brando currently has.

### Sources

- Eight Sleep hosted connector `get_device_status` (read-only, November 28, 2026): name, product type, online/away, side, timezone. The connector does not return serial, Wi-Fi MAC, firmware, or warranty.
- Gmail (brandojazz@gmail.com): invoice/receipt, Hub delivery email, Eight Sleep support thread with the MAC and Stanford Wi-Fi steps, and Stanford Services ticket INC02661123.
- Drive invoice PDF for order #8S.O25P.Y9JA.

---

## Notes for future updates

- If you add another device, give it its own section in both this file and the Google Doc, and keep them in sync.
- Prefer a screenshot or the Eight Sleep / iPad Settings screen over memory when filling unknown fields.

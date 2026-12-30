from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_workspace_settings_response_200_card_vault_status import GetWorkspaceSettingsResponse200CardVaultStatus
from ..models.get_workspace_settings_response_200_card_vault_suspended_reason_type_1 import GetWorkspaceSettingsResponse200CardVaultSuspendedReasonType1
from ..models.get_workspace_settings_response_200_card_vault_suspended_reason_type_2_type_1 import GetWorkspaceSettingsResponse200CardVaultSuspendedReasonType2Type1
from ..models.get_workspace_settings_response_200_card_vault_suspended_reason_type_3_type_1 import GetWorkspaceSettingsResponse200CardVaultSuspendedReasonType3Type1
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.get_workspace_settings_response_200_card_vault_price_per_card import GetWorkspaceSettingsResponse200CardVaultPricePerCard
  from ..models.get_workspace_settings_response_200_card_vault_usage import GetWorkspaceSettingsResponse200CardVaultUsage





T = TypeVar("T", bound="GetWorkspaceSettingsResponse200CardVault")



@_attrs_define
class GetWorkspaceSettingsResponse200CardVault:
    """ 
        Attributes:
            enabled (bool): Whether the card vault is on for this workspace (and its sub-workspaces).
            status (GetWorkspaceSettingsResponse200CardVaultStatus): `suspended`: a Repull invoice is unpaid — no new cards
                are tokenized and reveals are refused until it is paid.
            enabled_at (datetime.datetime | None):
            enabled_by (None | str): `apiKey:<id>` or `user:<id>`.
            delete_after_days (int | None): Days after check-out before a card is deleted automatically. `null` keeps cards.
                Default 30. Example: 30.
            suspended_reason (GetWorkspaceSettingsResponse200CardVaultSuspendedReasonType1 |
                GetWorkspaceSettingsResponse200CardVaultSuspendedReasonType2Type1 |
                GetWorkspaceSettingsResponse200CardVaultSuspendedReasonType3Type1 | None):
            pay_url (None | str): Where to pay the unpaid invoice, while suspended.
            price_per_card (GetWorkspaceSettingsResponse200CardVaultPricePerCard): Billed once per tokenized card on the
                monthly Repull invoice. Reveals and deletes are free.
            docs_url (str):  Example: https://repull.dev/docs/card-vault.
            cards_to_tokenize (int | Unset): While off: how many stored cards (current and future stays) turning it on would
                tokenize now, billed once each. Example: 20.
            tokenized_now (int | Unset): On the PATCH that turned it on: how many stored cards were tokenized at once.
                Example: 20.
            usage (GetWorkspaceSettingsResponse200CardVaultUsage | Unset): While on: this month (UTC) and all time.
     """

    enabled: bool
    status: GetWorkspaceSettingsResponse200CardVaultStatus
    enabled_at: datetime.datetime | None
    enabled_by: None | str
    delete_after_days: int | None
    suspended_reason: GetWorkspaceSettingsResponse200CardVaultSuspendedReasonType1 | GetWorkspaceSettingsResponse200CardVaultSuspendedReasonType2Type1 | GetWorkspaceSettingsResponse200CardVaultSuspendedReasonType3Type1 | None
    pay_url: None | str
    price_per_card: GetWorkspaceSettingsResponse200CardVaultPricePerCard
    docs_url: str
    cards_to_tokenize: int | Unset = UNSET
    tokenized_now: int | Unset = UNSET
    usage: GetWorkspaceSettingsResponse200CardVaultUsage | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_workspace_settings_response_200_card_vault_price_per_card import GetWorkspaceSettingsResponse200CardVaultPricePerCard
        from ..models.get_workspace_settings_response_200_card_vault_usage import GetWorkspaceSettingsResponse200CardVaultUsage
        enabled = self.enabled

        status = self.status.value

        enabled_at: None | str
        if isinstance(self.enabled_at, datetime.datetime):
            enabled_at = self.enabled_at.isoformat()
        else:
            enabled_at = self.enabled_at

        enabled_by: None | str
        enabled_by = self.enabled_by

        delete_after_days: int | None
        delete_after_days = self.delete_after_days

        suspended_reason: None | str
        if isinstance(self.suspended_reason, GetWorkspaceSettingsResponse200CardVaultSuspendedReasonType1):
            suspended_reason = self.suspended_reason.value
        elif isinstance(self.suspended_reason, GetWorkspaceSettingsResponse200CardVaultSuspendedReasonType2Type1):
            suspended_reason = self.suspended_reason.value
        elif isinstance(self.suspended_reason, GetWorkspaceSettingsResponse200CardVaultSuspendedReasonType3Type1):
            suspended_reason = self.suspended_reason.value
        else:
            suspended_reason = self.suspended_reason

        pay_url: None | str
        pay_url = self.pay_url

        price_per_card = self.price_per_card.to_dict()

        docs_url = self.docs_url

        cards_to_tokenize = self.cards_to_tokenize

        tokenized_now = self.tokenized_now

        usage: dict[str, Any] | Unset = UNSET
        if not isinstance(self.usage, Unset):
            usage = self.usage.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "enabled": enabled,
            "status": status,
            "enabledAt": enabled_at,
            "enabledBy": enabled_by,
            "deleteAfterDays": delete_after_days,
            "suspendedReason": suspended_reason,
            "payUrl": pay_url,
            "pricePerCard": price_per_card,
            "docsUrl": docs_url,
        })
        if cards_to_tokenize is not UNSET:
            field_dict["cardsToTokenize"] = cards_to_tokenize
        if tokenized_now is not UNSET:
            field_dict["tokenizedNow"] = tokenized_now
        if usage is not UNSET:
            field_dict["usage"] = usage

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_workspace_settings_response_200_card_vault_price_per_card import GetWorkspaceSettingsResponse200CardVaultPricePerCard
        from ..models.get_workspace_settings_response_200_card_vault_usage import GetWorkspaceSettingsResponse200CardVaultUsage
        d = dict(src_dict)
        enabled = d.pop("enabled")

        status = GetWorkspaceSettingsResponse200CardVaultStatus(d.pop("status"))




        def _parse_enabled_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                enabled_at_type_0 = isoparse(data)



                return enabled_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        enabled_at = _parse_enabled_at(d.pop("enabledAt"))


        def _parse_enabled_by(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        enabled_by = _parse_enabled_by(d.pop("enabledBy"))


        def _parse_delete_after_days(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        delete_after_days = _parse_delete_after_days(d.pop("deleteAfterDays"))


        def _parse_suspended_reason(data: object) -> GetWorkspaceSettingsResponse200CardVaultSuspendedReasonType1 | GetWorkspaceSettingsResponse200CardVaultSuspendedReasonType2Type1 | GetWorkspaceSettingsResponse200CardVaultSuspendedReasonType3Type1 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                suspended_reason_type_1 = GetWorkspaceSettingsResponse200CardVaultSuspendedReasonType1(data)



                return suspended_reason_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                suspended_reason_type_2_type_1 = GetWorkspaceSettingsResponse200CardVaultSuspendedReasonType2Type1(data)



                return suspended_reason_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                suspended_reason_type_3_type_1 = GetWorkspaceSettingsResponse200CardVaultSuspendedReasonType3Type1(data)



                return suspended_reason_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetWorkspaceSettingsResponse200CardVaultSuspendedReasonType1 | GetWorkspaceSettingsResponse200CardVaultSuspendedReasonType2Type1 | GetWorkspaceSettingsResponse200CardVaultSuspendedReasonType3Type1 | None, data)

        suspended_reason = _parse_suspended_reason(d.pop("suspendedReason"))


        def _parse_pay_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        pay_url = _parse_pay_url(d.pop("payUrl"))


        price_per_card = GetWorkspaceSettingsResponse200CardVaultPricePerCard.from_dict(d.pop("pricePerCard"))




        docs_url = d.pop("docsUrl")

        cards_to_tokenize = d.pop("cardsToTokenize", UNSET)

        tokenized_now = d.pop("tokenizedNow", UNSET)

        _usage = d.pop("usage", UNSET)
        usage: GetWorkspaceSettingsResponse200CardVaultUsage | Unset
        if isinstance(_usage,  Unset):
            usage = UNSET
        else:
            usage = GetWorkspaceSettingsResponse200CardVaultUsage.from_dict(_usage)




        get_workspace_settings_response_200_card_vault = cls(
            enabled=enabled,
            status=status,
            enabled_at=enabled_at,
            enabled_by=enabled_by,
            delete_after_days=delete_after_days,
            suspended_reason=suspended_reason,
            pay_url=pay_url,
            price_per_card=price_per_card,
            docs_url=docs_url,
            cards_to_tokenize=cards_to_tokenize,
            tokenized_now=tokenized_now,
            usage=usage,
        )


        get_workspace_settings_response_200_card_vault.additional_properties = d
        return get_workspace_settings_response_200_card_vault

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties

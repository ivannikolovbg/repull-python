from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.import_notice import ImportNotice
  from ..models.rate_plan import RatePlan
  from ..models.rate_plan_list_response_capabilities import RatePlanListResponseCapabilities
  from ..models.rate_plan_list_response_link_errors_item import RatePlanListResponseLinkErrorsItem





T = TypeVar("T", bound="RatePlanListResponse")



@_attrs_define
class RatePlanListResponse:
    """ 
        Attributes:
            data (list[RatePlan] | Unset):
            sync_error (None | str | Unset): A channel that could not be read (the others are listed); null when every
                channel answered.
            link_errors (list[RatePlanListResponseLinkErrorsItem] | Unset): Expedia, only when Partner Central could not say
                which plans are derived from which (for example a room type with several standalone plans): the plans are
                listed, but derived plans may show as `type: standalone`.
            warnings (list[str] | Unset): Set with `linkErrors`: what the caller should know about the list.
            capabilities (RatePlanListResponseCapabilities | Unset): Only when Partner Central does not offer linked plans
                on the listing's property right now.
            import_notice (ImportNotice | Unset): Added to the body of every data read (reservations, conversations and
                messages, listings and properties, calendar, transactions and payouts, reviews, guests, inquiries, summaries —
                unified and per channel) while an import of a connected account in scope is still running: the first import
                after connecting, a room mapping or a reconnect. Lists, totals and counts in that response are not final — an
                item not imported yet is missing, not absent. A per-channel read is in scope of that channel's imports, and
                `?account_id=` narrows it to that account. The same response's `dataFreshness` says `reason: "importing"`. It
                disappears once the import completes (the `account.import.completed` webhook) or fails. Tell the user the import
                is still running; never present missing items as empty or totals as final.
     """

    data: list[RatePlan] | Unset = UNSET
    sync_error: None | str | Unset = UNSET
    link_errors: list[RatePlanListResponseLinkErrorsItem] | Unset = UNSET
    warnings: list[str] | Unset = UNSET
    capabilities: RatePlanListResponseCapabilities | Unset = UNSET
    import_notice: ImportNotice | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.import_notice import ImportNotice
        from ..models.rate_plan import RatePlan
        from ..models.rate_plan_list_response_capabilities import RatePlanListResponseCapabilities
        from ..models.rate_plan_list_response_link_errors_item import RatePlanListResponseLinkErrorsItem
        data: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = []
            for data_item_data in self.data:
                data_item = data_item_data.to_dict()
                data.append(data_item)



        sync_error: None | str | Unset
        if isinstance(self.sync_error, Unset):
            sync_error = UNSET
        else:
            sync_error = self.sync_error

        link_errors: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.link_errors, Unset):
            link_errors = []
            for link_errors_item_data in self.link_errors:
                link_errors_item = link_errors_item_data.to_dict()
                link_errors.append(link_errors_item)



        warnings: list[str] | Unset = UNSET
        if not isinstance(self.warnings, Unset):
            warnings = self.warnings



        capabilities: dict[str, Any] | Unset = UNSET
        if not isinstance(self.capabilities, Unset):
            capabilities = self.capabilities.to_dict()

        import_notice: dict[str, Any] | Unset = UNSET
        if not isinstance(self.import_notice, Unset):
            import_notice = self.import_notice.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if data is not UNSET:
            field_dict["data"] = data
        if sync_error is not UNSET:
            field_dict["syncError"] = sync_error
        if link_errors is not UNSET:
            field_dict["linkErrors"] = link_errors
        if warnings is not UNSET:
            field_dict["warnings"] = warnings
        if capabilities is not UNSET:
            field_dict["capabilities"] = capabilities
        if import_notice is not UNSET:
            field_dict["importNotice"] = import_notice

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.import_notice import ImportNotice
        from ..models.rate_plan import RatePlan
        from ..models.rate_plan_list_response_capabilities import RatePlanListResponseCapabilities
        from ..models.rate_plan_list_response_link_errors_item import RatePlanListResponseLinkErrorsItem
        d = dict(src_dict)
        _data = d.pop("data", UNSET)
        data: list[RatePlan] | Unset = UNSET
        if _data is not UNSET:
            data = []
            for data_item_data in _data:
                data_item = RatePlan.from_dict(data_item_data)



                data.append(data_item)


        def _parse_sync_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sync_error = _parse_sync_error(d.pop("syncError", UNSET))


        _link_errors = d.pop("linkErrors", UNSET)
        link_errors: list[RatePlanListResponseLinkErrorsItem] | Unset = UNSET
        if _link_errors is not UNSET:
            link_errors = []
            for link_errors_item_data in _link_errors:
                link_errors_item = RatePlanListResponseLinkErrorsItem.from_dict(link_errors_item_data)



                link_errors.append(link_errors_item)


        warnings = cast(list[str], d.pop("warnings", UNSET))


        _capabilities = d.pop("capabilities", UNSET)
        capabilities: RatePlanListResponseCapabilities | Unset
        if isinstance(_capabilities,  Unset):
            capabilities = UNSET
        else:
            capabilities = RatePlanListResponseCapabilities.from_dict(_capabilities)




        _import_notice = d.pop("importNotice", UNSET)
        import_notice: ImportNotice | Unset
        if isinstance(_import_notice,  Unset):
            import_notice = UNSET
        else:
            import_notice = ImportNotice.from_dict(_import_notice)




        rate_plan_list_response = cls(
            data=data,
            sync_error=sync_error,
            link_errors=link_errors,
            warnings=warnings,
            capabilities=capabilities,
            import_notice=import_notice,
        )


        rate_plan_list_response.additional_properties = d
        return rate_plan_list_response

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

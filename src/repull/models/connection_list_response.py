from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.billing_notice import BillingNotice
  from ..models.connection import Connection
  from ..models.pagination import Pagination
  from ..models.plan_notice import PlanNotice





T = TypeVar("T", bound="ConnectionListResponse")



@_attrs_define
class ConnectionListResponse:
    """ 
        Attributes:
            plan_notice (PlanNotice | Unset): Added to the body of EVERY JSON response (success or error, except bare arrays
                and 5xx) while the workspace is connected to more listings than its plan lets it use — so a developer reading
                any payload, or an AI assistant relaying it, sees it. Connect keeps every listing it finds, but on a capped plan
                only as many as the plan allows are active; the rest are held back inactive and keep syncing. The same responses
                also carry the `X-Repull-Listings-Held-Back` and `X-Repull-Active-Listing-Limit` headers. All data for a held-
                back listing (reservations, messages, calendar, transactions, payouts, reviews) is hidden until it is activated.
                Using a held-back listing answers `403 listing_inactive` with `reason: "plan_limit"`. Tell the user: they can
                see the held-back listings with `GET /v1/listings?status=all`, choose which are active with `POST
                /v1/listings/status`, or upgrade.
            billing_notice (BillingNotice | Unset): Added to the body of every successful (2xx) JSON object response while
                the plan's last renewal payment failed (the subscription is past_due or unpaid). It never blocks a request: API
                access keeps working while Stripe retries the card. Tell the user: pay the invoice at `payUrl`, or update the
                card at `billingUrl`. It disappears once the invoice is paid.
            data (list[Connection] | Unset):
            pagination (Pagination | Unset): Canonical cursor-based pagination envelope. Pass `nextCursor` back as
                `?cursor=` to fetch the next page; stop when `hasMore` is `false`. The cursor is opaque base64 — do not parse or
                construct it by hand.
     """

    plan_notice: PlanNotice | Unset = UNSET
    billing_notice: BillingNotice | Unset = UNSET
    data: list[Connection] | Unset = UNSET
    pagination: Pagination | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.billing_notice import BillingNotice
        from ..models.connection import Connection
        from ..models.pagination import Pagination
        from ..models.plan_notice import PlanNotice
        plan_notice: dict[str, Any] | Unset = UNSET
        if not isinstance(self.plan_notice, Unset):
            plan_notice = self.plan_notice.to_dict()

        billing_notice: dict[str, Any] | Unset = UNSET
        if not isinstance(self.billing_notice, Unset):
            billing_notice = self.billing_notice.to_dict()

        data: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = []
            for data_item_data in self.data:
                data_item = data_item_data.to_dict()
                data.append(data_item)



        pagination: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pagination, Unset):
            pagination = self.pagination.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if plan_notice is not UNSET:
            field_dict["planNotice"] = plan_notice
        if billing_notice is not UNSET:
            field_dict["billingNotice"] = billing_notice
        if data is not UNSET:
            field_dict["data"] = data
        if pagination is not UNSET:
            field_dict["pagination"] = pagination

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.billing_notice import BillingNotice
        from ..models.connection import Connection
        from ..models.pagination import Pagination
        from ..models.plan_notice import PlanNotice
        d = dict(src_dict)
        _plan_notice = d.pop("planNotice", UNSET)
        plan_notice: PlanNotice | Unset
        if isinstance(_plan_notice,  Unset):
            plan_notice = UNSET
        else:
            plan_notice = PlanNotice.from_dict(_plan_notice)




        _billing_notice = d.pop("billingNotice", UNSET)
        billing_notice: BillingNotice | Unset
        if isinstance(_billing_notice,  Unset):
            billing_notice = UNSET
        else:
            billing_notice = BillingNotice.from_dict(_billing_notice)




        _data = d.pop("data", UNSET)
        data: list[Connection] | Unset = UNSET
        if _data is not UNSET:
            data = []
            for data_item_data in _data:
                data_item = Connection.from_dict(data_item_data)



                data.append(data_item)


        _pagination = d.pop("pagination", UNSET)
        pagination: Pagination | Unset
        if isinstance(_pagination,  Unset):
            pagination = UNSET
        else:
            pagination = Pagination.from_dict(_pagination)




        connection_list_response = cls(
            plan_notice=plan_notice,
            billing_notice=billing_notice,
            data=data,
            pagination=pagination,
        )


        connection_list_response.additional_properties = d
        return connection_list_response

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
